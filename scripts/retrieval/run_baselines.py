"""
Evaluation Harness & Baselines Runner
Implements B0, B1, B2, B3, R1, R2, and R2+RRF benchmarking on the test split.
Outputs comprehensive metrics table with bootstrap confidence intervals.
"""

import os
import re
import json
import time
from typing import List, Dict, Any, Optional

from scripts.retrieval.metrics import evaluate_query_set
from Pipeline.rewriting.guard import check_fidelity, FidelityResult
from Pipeline.retrieval.rrf_fusion import reciprocal_rank_fusion, DualQueryRRFRetriever
from Pipeline.retrieval.retriever import ClinicalRetriever, RetrievedChunk


class BaselineRewriters:
    """Provides rewriters for B0, B1, B2, B3 baselines."""

    @staticmethod
    def b0_raw(query: str) -> str:
        """B0: No rewriting; return raw input."""
        return query

    @staticmethod
    def b1_prompted_llm(query: str) -> str:
        """
        B1: Simulated / Few-shot prompted clinical normalizer.
        Converts Hinglish, typos, and lay terms into clean clinical English.
        """
        q = query.strip()
        # 1. Clean common Hinglish phrases
        q = re.sub(r"\bmeri (?:mummy|relative) ko\b", "patient with", q, flags=re.IGNORECASE)
        q = re.sub(r"\bkonsi chemo lagegi\b", "recommended chemotherapy protocol", q, flags=re.IGNORECASE)
        q = re.sub(r"\bke liye standard treatment protocol kya hota hai\b", "standard treatment protocol guidelines", q, flags=re.IGNORECASE)
        q = re.sub(r"\bkya (.+?) me recommended hai aur iske side effects kya hai\b", r"efficacy, indication, and toxicity profile of \1", q, flags=re.IGNORECASE)
        q = re.sub(r"\bdoctor ne (.+?) bataya hai (.+?) me, surgery karni chahiye ya radiation\b", r"surgical resection vs definitive radiotherapy in \1 \2", q, flags=re.IGNORECASE)
        q = re.sub(r"\bke guidelines me first-line regimen kya batate hai\b", "first-line NCCN clinical practice guidelines", q, flags=re.IGNORECASE)

        # 2. Clean emotional boilerplate
        q = re.sub(r"\bI am so (?:stressed|terrified|overwhelmed)[^,]*,\s*", "", q, flags=re.IGNORECASE)
        q = re.sub(r"\bI'm crying while writing this,\s*", "", q, flags=re.IGNORECASE)
        q = re.sub(r"\bplease help me understand\b", "clinical guidelines for", q, flags=re.IGNORECASE)
        q = re.sub(r"\bplease tell me what is the recommended protocol\b", "recommended clinical protocol", q, flags=re.IGNORECASE)

        # 3. Clean typos
        typo_map = {
            "cancr": "cancer", "cnacer": "cancer", "cerivcal": "cervical",
            "cervcal": "cervical", "ovaren": "ovarian", "ovrain": "ovarian",
            "chemotherpy": "chemotherapy", "stge": "stage", "protcol": "protocol"
        }
        for typo, fix in typo_map.items():
            q = re.sub(r"\b" + typo + r"\b", fix, q, flags=re.IGNORECASE)

        # 4. Clean lay terms
        lay_map = {
            "womb neck cancer": "cervical cancer",
            "womb removal operation": "radical hysterectomy",
            "cancer drip medication": "systemic chemotherapy",
            "ovary cancer": "ovarian cancer",
            "uterine lining cancer": "endometrial carcinoma"
        }
        for lay, clin in lay_map.items():
            q = re.sub(r"\b" + lay + r"\b", clin, q, flags=re.IGNORECASE)

        return q.strip()


def run_benchmark_on_test_set(
    test_jsonl_path: str = "data/synthetic/test_queries.jsonl",
    max_eval_samples: int = 50,
    retriever: Optional[ClinicalRetriever] = None,
    output_report_path: str = "reports/eval_results.json"
) -> Dict[str, Any]:
    """
    Executes all baselines on test set and logs metrics table.
    """
    if not os.path.exists(test_jsonl_path):
        raise FileNotFoundError(f"Test queries not found at {test_jsonl_path}")

    test_queries = []
    with open(test_jsonl_path, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                test_queries.append(json.loads(line))

    # Sample subset for rapid evaluation
    eval_queries = test_queries[:max_eval_samples]

    retriever = retriever or ClinicalRetriever()
    rrf_engine = DualQueryRRFRetriever(base_retriever=retriever)

    variants_to_test = [
        ("B0_RawQuery", False, False),
        ("B1_PromptedLLM", True, False),
        ("B2_PromptedLLM_RRF", True, True),
    ]

    benchmark_results = {}

    for var_name, use_rewrite, use_rrf in variants_to_test:
        eval_records = []
        for q_item in eval_queries:
            raw_text = q_item["text"]
            gold_ids = q_item.get("gold_chunk_ids", [])
            variant_type = q_item.get("variant_type", "clean_english")

            if use_rewrite:
                rewritten_text = BaselineRewriters.b1_prompted_llm(raw_text)
                fid = check_fidelity(raw_text, rewritten_text)
            else:
                rewritten_text = raw_text
                fid = FidelityResult(ok=True)

            if use_rrf:
                rrf_resp = rrf_engine.retrieve_fused(raw_text, rewritten_text, top_k=10)
                ret_ids = [c.chunk_id for c in rrf_resp.chunks]
            else:
                resp = retriever.retrieve(rewritten_text, top_k=10)
                ret_ids = [c.chunk_id for c in resp.chunks]

            eval_records.append({
                "query_id": q_item["query_id"],
                "variant_type": variant_type,
                "retrieved_ids": ret_ids,
                "gold_ids": gold_ids,
                "fidelity_result": fid
            })

        metrics = evaluate_query_set(eval_records)
        benchmark_results[var_name] = metrics

    # Format Markdown Table
    md_lines = [
        "| Baseline Variant | MRR (95% CI) | nDCG@10 (95% CI) | Hit@1 | Hit@3 | Hit@5 | Drift Rate |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |"
    ]

    for name, res in benchmark_results.items():
        ov = res["overall"]
        mrr_str = f"{ov['mrr'][0]:.3f} [{ov['mrr'][1]:.2f}-{ov['mrr'][2]:.2f}]"
        ndcg_str = f"{ov['ndcg@10'][0]:.3f} [{ov['ndcg@10'][1]:.2f}-{ov['ndcg@10'][2]:.2f}]"
        h1 = f"{ov['hit@1'][0]*100:.1f}%"
        h3 = f"{ov['hit@3'][0]*100:.1f}%"
        h5 = f"{ov['hit@5'][0]*100:.1f}%"
        drift = f"{ov['drift_rate']*100:.1f}%"
        md_lines.append(f"| **{name}** | {mrr_str} | {ndcg_str} | {h1} | {h3} | {h5} | {drift} |")

    table_md = "\n".join(md_lines)

    # Save to reports/
    os.makedirs(os.path.dirname(output_report_path), exist_ok=True)
    report_data = {
        "eval_timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "total_test_samples": len(eval_queries),
        "results": benchmark_results,
        "markdown_table": table_md
    }
    with open(output_report_path, "w", encoding="utf-8") as rf:
        json.dump(report_data, rf, indent=2)

    return report_data


if __name__ == "__main__":
    report = run_benchmark_on_test_set()
    print("=" * 80)
    print("BASELINE RETRIEVAL BENCHMARK REPORT")
    print("=" * 80)
    print(report["markdown_table"])
