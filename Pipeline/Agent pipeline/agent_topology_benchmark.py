"""
200-Question Benchmark: 1-Agent vs. Few-Agent (4 Clusters) vs. 11-Agent (Specialists)
Locked Retrieval: Vanilla RL (Without-LAQA / RL Vanilla from data/benchmark_results_200.json)
Locked LLM: Ollama llama3.2:3b (same LLM, different system prompts)

Includes:
- Incremental checkpointing & resume support (data/agent_topology_benchmark_200.json)
- Quantitative metrics: Clinical Entity Recall, Citation Accuracy, Hallucination Rate, Category Rule Adherence
- Qualitative / Empathy metrics: Empathy Framing Score, Flesch Reading Ease, + optional Blinded LLM-as-a-Judge
- Side-by-side CSV export for human inspection of phrasing & tone
"""

import os
import re
import sys
import csv
import json
import time
import random
import argparse
import logging
from typing import Dict, List, Any, Optional, Set
import numpy as np
import pandas as pd

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from topology_agents import (
    CATEGORIES_11,
    CATEGORY_SPECIFICATIONS,
    TAXONOMY_27_TO_11,
    OllamaChatClient,
    MonolithicSingleAgent,
    FewClusterAgents,
    ElevenSpecialistAgents,
    format_evidence_for_prompt,
)
from Pipeline.rewriting.guard import extract_cancer_types, extract_drugs, extract_stages

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("AgentTopologyBenchmark")

BENCHMARK_200_JSON = os.path.join(PROJECT_ROOT, "data", "benchmark_results_200.json")
CATALOG_CSV = os.path.join(PROJECT_ROOT, "Pipeline", "chunks", "ONLY_METADATA_CATALOG.csv")
OUT_JSON = os.path.join(PROJECT_ROOT, "data", "agent_topology_benchmark_200.json")
OUT_SUMMARY_CSV = os.path.join(PROJECT_ROOT, "data", "agent_topology_comparison.csv")
OUT_SIDE_BY_SIDE_CSV = os.path.join(PROJECT_ROOT, "data", "agent_topology_side_by_side.csv")


def load_chunk_store(needed_ids: Set[str]) -> Dict[str, Dict[str, Any]]:
    """Loads full chunk text from ChromaDB + metadata from ONLY_METADATA_CATALOG.csv."""
    catalog_map: Dict[str, Dict[str, Any]] = {}
    if os.path.exists(CATALOG_CSV):
        df = pd.read_csv(CATALOG_CSV)
        catalog_map = df.set_index("Chunk_ID").to_dict(orient="index")

    from Pipeline.retrieval.retriever import ClinicalRetriever
    retriever = ClinicalRetriever()
    id_list = sorted(needed_ids)
    doc_texts: Dict[str, str] = {}
    batch_size = 200
    for i in range(0, len(id_list), batch_size):
        batch = id_list[i:i + batch_size]
        res = retriever.collection.get(ids=batch, include=["documents", "metadatas"])
        for cid, doc, meta in zip(res.get("ids", []), res.get("documents", []), res.get("metadatas", [])):
            cat_info = catalog_map.get(cid, {})
            doc_texts[cid] = {
                "chunk_id": cid,
                "text": doc or cat_info.get("Clinical_Summary", ""),
                "source_document": cat_info.get("Source_Document") or (meta or {}).get("source_document", "Unknown"),
                "source_page": cat_info.get("Source_Page") or (meta or {}).get("source_page", "Unknown"),
                "cancer_type": cat_info.get("Cancer_Type") or (meta or {}).get("cancer_type", "Unknown"),
                "clinical_stage": cat_info.get("Clinical_Stage") or (meta or {}).get("clinical_stage", "Unknown"),
                "treatment_modality": cat_info.get("Treatment_Modality") or (meta or {}).get("treatment_modality", "Unknown"),
                "drugs_mentioned": str(cat_info.get("Drugs_Mentioned", "")),
                "dosages_regimens": str(cat_info.get("Dosages_And_Regimens", "")),
                "procedures": str(cat_info.get("Procedures", "")),
                "clinical_summary": str(cat_info.get("Clinical_Summary", "")),
            }
    return doc_texts


def _count_syllables(word: str) -> int:
    word = re.sub(r"[^a-z]", "", word.lower())
    if not word:
        return 0
    if len(word) <= 3:
        return 1
    vowels = "aeiouy"
    count = 0
    prev_v = False
    for ch in word:
        is_v = ch in vowels
        if is_v and not prev_v:
            count += 1
        prev_v = is_v
    if word.endswith("e") and count > 1:
        count -= 1
    return max(1, count)


def flesch_reading_ease(text: str) -> float:
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    words = re.findall(r"\b[a-zA-Z]+\b", text)
    if not sentences or not words:
        return 0.0
    syllables = sum(_count_syllables(w) for w in words)
    score = 206.835 - 1.015 * (len(words) / len(sentences)) - 84.6 * (syllables / len(words))
    return round(max(0.0, min(100.0, score)), 2)


EMPATHY_CUES = [
    r"\b(understand|reassur|comfort|support|care|concern|important|helpful|clear|gentle|consult|oncologist|healthcare team|doctor)\b",
    r"\b(please note|keep in mind|it is important|we recommend discussing)\b",
]


def score_answer_metrics(
    answer_text: str,
    true_cat_11: str,
    retrieved_chunks: List[Dict[str, Any]],
    expected_chunks: List[Dict[str, Any]],
    chunk_store: Dict[str, Dict[str, Any]],
) -> Dict[str, Any]:
    ans_lower = answer_text.lower()

    # 1. Citation completeness: checks [Doc: ...] tag or explicit guideline/document reference
    retrieved_docs = {str(c.get("source_document", "")).lower() for c in retrieved_chunks if c.get("source_document")}
    has_doc_tag = bool(re.search(r"\[doc[:\s]", ans_lower))
    doc_tokens = set()
    for d in retrieved_docs:
        stem = re.sub(r"^\d+_", "", d).replace(".pdf", "")
        for tok in re.split(r"[_\W]+", stem):
            if len(tok) >= 4 and tok not in {"cancer", "clinical", "practice", "guidelines", "guideline", "report", "patient", "patients"}:
                doc_tokens.add(tok)
    cited_valid_doc = any(doc[:18] in ans_lower for doc in retrieved_docs if len(doc) >= 10) or any(
        re.search(r"\b" + re.escape(tok) + r"\b", ans_lower) for tok in doc_tokens
    )
    citation_score = 1.0 if (has_doc_tag and cited_valid_doc) else (0.75 if cited_valid_doc else (0.5 if has_doc_tag else 0.0))

    # 2. Hallucination check against retrieved evidence text
    evidence_blob = " ".join(
        f"{c.get('text', '')} {c.get('drugs_mentioned', '')} {c.get('cancer_type', '')} {c.get('clinical_stage', '')}"
        for c in retrieved_chunks
    ).lower()

    ev_drugs = extract_drugs(evidence_blob)
    ans_drugs = extract_drugs(ans_lower)
    halluc_drugs = [d for d in ans_drugs if d not in ev_drugs]

    ev_cancers = extract_cancer_types(evidence_blob)
    ans_cancers = extract_cancer_types(ans_lower)
    halluc_cancers = [c for c in ans_cancers if c not in ev_cancers]

    hallucination_count = len(halluc_drugs) + len(halluc_cancers)
    hallucination_free = 1.0 if hallucination_count == 0 else 0.0

    # 3. Clinical Entity Recall against gold expected chunks
    gold_blob = " ".join(
        f"{chunk_store.get(ec['chunk_id'], {}).get('drugs_mentioned', '')} "
        f"{chunk_store.get(ec['chunk_id'], {}).get('clinical_stage', '')} "
        f"{chunk_store.get(ec['chunk_id'], {}).get('clinical_summary', '')}"
        for ec in expected_chunks
    ).lower()
    gold_entities = extract_drugs(gold_blob) | extract_stages(gold_blob)
    ans_entities = ans_drugs | extract_stages(ans_lower)
    if gold_entities:
        entity_recall = round(len(gold_entities.intersection(ans_entities)) / len(gold_entities), 4)
    else:
        entity_recall = 1.0 if ans_entities else 0.5

    # 4. Category Rule Adherence (checks category-specific clinical cues)
    cues = CATEGORY_SPECIFICATIONS.get(true_cat_11, CATEGORY_SPECIFICATIONS["general"])["cues"]
    cue_hits = sum(1 for p in cues if re.search(p, ans_lower))
    rule_adherence = 1.0 if cue_hits > 0 else 0.0

    # 5. Empathy & Patient-Supportive Framing
    empathy_hits = sum(len(re.findall(p, ans_lower)) for p in EMPATHY_CUES)
    empathy_framing = round(min(1.0, empathy_hits / 3.0), 4)

    # 6. Readability
    readability = flesch_reading_ease(answer_text)

    return {
        "citation_score": citation_score,
        "hallucination_count": hallucination_count,
        "hallucination_free": hallucination_free,
        "entity_recall": entity_recall,
        "rule_adherence": rule_adherence,
        "empathy_framing": empathy_framing,
        "flesch_reading_ease": readability,
        "word_count": len(answer_text.split()),
    }


def blind_llm_judge(
    judge_client: OllamaChatClient,
    question: str,
    evidence_text: str,
    answers: Dict[str, str],
) -> Dict[str, Any]:
    """Blinded side-by-side LLM-as-a-Judge across 1_agent, few_agent, 11_agent."""
    keys = ["1_agent", "few_agent", "11_agent"]
    shuffled = keys[:]
    random.shuffle(shuffled)
    labels = ["Response A", "Response B", "Response C"]
    label_to_key = {lbl: k for lbl, k in zip(labels, shuffled)}

    judge_sys = (
        "You are an impartial clinical oncology quality evaluator. "
        "Rate each anonymized response from 1 to 5 (5=best) on: empathy, phrasing, completeness, faithfulness. "
        "Also pick the overall best response label ('Response A', 'Response B', or 'Response C'). "
        "Respond ONLY with valid JSON matching: "
        '{"scores": {"Response A": {"empathy": 4, "phrasing": 4, "completeness": 4, "faithfulness": 4}, ...}, "winner": "Response A"}'
    )
    judge_user = (
        f"QUESTION: {question}\n\nEVIDENCE EXCERPTS:\n{evidence_text[:2500]}\n\n"
        + "\n\n".join(f"=== {lbl} ===\n{answers[label_to_key[lbl]]}" for lbl in labels)
    )
    try:
        res = judge_client.chat(judge_sys, judge_user)
        m = re.search(r"\{.*\}", res["text"], flags=re.DOTALL)
        parsed = json.loads(m.group(0)) if m else {}
        mapped_scores = {}
        for lbl, k in label_to_key.items():
            s = parsed.get("scores", {}).get(lbl, {})
            mapped_scores[k] = {
                "empathy": float(s.get("empathy", 3)) / 5.0,
                "phrasing": float(s.get("phrasing", 3)) / 5.0,
                "completeness": float(s.get("completeness", 3)) / 5.0,
                "faithfulness": float(s.get("faithfulness", 3)) / 5.0,
            }
        winner_lbl = parsed.get("winner", "")
        winner_key = label_to_key.get(winner_lbl, "tie")
        return {"scores": mapped_scores, "winner": winner_key}
    except Exception as e:
        logger.warning(f"Judge parse error: {e}")
        return {"scores": {}, "winner": "error"}


def run_benchmark(
    model_name: str = "llama3.2:3b",
    limit: Optional[int] = None,
    judge_model: Optional[str] = None,
    resume: bool = True,
    prompt_mode: str = "precision",
    suffix: str = "_precision",
    num_predict: int = 512,
):
    out_json = os.path.join(PROJECT_ROOT, "data", f"agent_topology_benchmark_200{suffix}.json")
    out_summary_csv = os.path.join(PROJECT_ROOT, "data", f"agent_topology_comparison{suffix}.csv")
    out_side_csv = os.path.join(PROJECT_ROOT, "data", f"agent_topology_side_by_side{suffix}.csv")

    with open(BENCHMARK_200_JSON, "r", encoding="utf-8") as f:
        bench_data = json.load(f)
    records = bench_data["records"]
    if limit:
        records = records[:limit]

    needed_ids: Set[str] = set()
    for r in records:
        for c in r.get("rl_vanilla_chunks", []):
            needed_ids.add(c["chunk_id"])
        for c in r.get("expected_chunks", []):
            needed_ids.add(c["chunk_id"])

    logger.info(f"Loading {len(needed_ids)} unique chunks from ChromaDB & catalog...")
    chunk_store = load_chunk_store(needed_ids)

    client = OllamaChatClient(model=model_name, temperature=0.0, num_predict=num_predict, timeout=180)
    judge_client = OllamaChatClient(model=judge_model, temperature=0.0, num_predict=256, timeout=180) if judge_model else None

    agent_1 = MonolithicSingleAgent(client, prompt_mode=prompt_mode)
    agent_few = FewClusterAgents(client, prompt_mode=prompt_mode)
    agent_11 = ElevenSpecialistAgents(client, prompt_mode=prompt_mode)

    completed: Dict[str, Dict[str, Any]] = {}
    if resume and os.path.exists(out_json):
        try:
            prev = json.load(open(out_json, "r", encoding="utf-8"))
            for item in prev.get("records", []):
                completed[item["id"]] = item
            logger.info(f"Resuming from checkpoint: {len(completed)}/{len(records)} already done.")
        except Exception:
            pass

    out_records: List[Dict[str, Any]] = []
    total = len(records)

    for idx, rec in enumerate(records, 1):
        qid = rec["id"]
        if qid in completed:
            out_records.append(completed[qid])
            continue

        q_text = rec["question"]
        true_cat_27 = rec["category"]
        true_cat_11 = TAXONOMY_27_TO_11.get(true_cat_27, "general")

        # Locked Vanilla RL top-5 chunks
        rl_v_chunks = [chunk_store[c["chunk_id"]] for c in rec.get("rl_vanilla_chunks", []) if c["chunk_id"] in chunk_store]
        evidence_text = format_evidence_for_prompt(rl_v_chunks)

        res_1 = agent_1.run(q_text, evidence_text)
        res_few = agent_few.run(q_text, evidence_text)
        res_11 = agent_11.run(q_text, evidence_text)

        m_1 = score_answer_metrics(res_1.answer_text, true_cat_11, rl_v_chunks, rec.get("expected_chunks", []), chunk_store)
        m_few = score_answer_metrics(res_few.answer_text, true_cat_11, rl_v_chunks, rec.get("expected_chunks", []), chunk_store)
        m_11 = score_answer_metrics(res_11.answer_text, true_cat_11, rl_v_chunks, rec.get("expected_chunks", []), chunk_store)

        judge_out = None
        if judge_client:
            judge_out = blind_llm_judge(
                judge_client,
                q_text,
                evidence_text,
                {"1_agent": res_1.answer_text, "few_agent": res_few.answer_text, "11_agent": res_11.answer_text},
            )

        item = {
            "id": qid,
            "question": q_text,
            "category_27": true_cat_27,
            "category_11": true_cat_11,
            "complexity": rec.get("complexity", ""),
            "is_blended": rec.get("is_blended", False),
            "rl_vanilla_chunk_ids": [c["chunk_id"] for c in rl_v_chunks],
            "1_agent": {**m_1, "llm_calls": res_1.llm_calls, "prompt_tokens": res_1.prompt_tokens, "completion_tokens": res_1.completion_tokens, "latency_ms": res_1.latency_ms, "system_prompt_chars": res_1.system_prompt_chars, "routed_11": res_1.routed_categories_11, "answer": res_1.answer_text},
            "few_agent": {**m_few, "llm_calls": res_few.llm_calls, "prompt_tokens": res_few.prompt_tokens, "completion_tokens": res_few.completion_tokens, "latency_ms": res_few.latency_ms, "system_prompt_chars": res_few.system_prompt_chars, "routed_clusters": res_few.routed_clusters, "answer": res_few.answer_text},
            "11_agent": {**m_11, "llm_calls": res_11.llm_calls, "prompt_tokens": res_11.prompt_tokens, "completion_tokens": res_11.completion_tokens, "latency_ms": res_11.latency_ms, "system_prompt_chars": res_11.system_prompt_chars, "routed_11": res_11.routed_categories_11, "answer": res_11.answer_text},
            "judge": judge_out,
        }
        out_records.append(item)

        if idx % 5 == 0 or idx == total:
            _save_outputs(out_records, model_name, judge_model, prompt_mode, out_json, out_summary_csv, out_side_csv)
        logger.info(
            f"[{idx}/{total}] {qid} ({true_cat_11}) | "
            f"Adh: 1={m_1['rule_adherence']:.0f} Few={m_few['rule_adherence']:.0f} 11={m_11['rule_adherence']:.0f} | "
            f"Cit: 1={m_1['citation_score']} Few={m_few['citation_score']} 11={m_11['citation_score']} | "
            f"Lat(s): {res_1.latency_ms/1000:.1f}/{res_few.latency_ms/1000:.1f}/{res_11.latency_ms/1000:.1f}"
        )

    _save_outputs(out_records, model_name, judge_model, prompt_mode, out_json, out_summary_csv, out_side_csv)
    logger.info(f"Completed {len(out_records)} questions. Results saved to {out_json}")


def _save_outputs(
    out_records: List[Dict[str, Any]],
    model_name: str,
    judge_model: Optional[str],
    prompt_mode: str = "precision",
    out_json: str = OUT_JSON,
    out_summary_csv: str = OUT_SUMMARY_CSV,
    out_side_csv: str = OUT_SIDE_BY_SIDE_CSV,
):
    summary = {}
    for topo in ["1_agent", "few_agent", "11_agent"]:
        vals = [r[topo] for r in out_records if topo in r]
        if not vals:
            continue
        summary[topo] = {
            "count": len(vals),
            "avg_entity_recall": round(float(np.mean([v["entity_recall"] for v in vals])), 4),
            "avg_citation_score": round(float(np.mean([v["citation_score"] for v in vals])), 4),
            "hallucination_free_rate": round(float(np.mean([v["hallucination_free"] for v in vals])), 4),
            "avg_rule_adherence": round(float(np.mean([v["rule_adherence"] for v in vals])), 4),
            "avg_empathy_framing": round(float(np.mean([v["empathy_framing"] for v in vals])), 4),
            "avg_flesch_reading_ease": round(float(np.mean([v["flesch_reading_ease"] for v in vals])), 2),
            "avg_word_count": round(float(np.mean([v["word_count"] for v in vals])), 1),
            "avg_llm_calls": round(float(np.mean([v["llm_calls"] for v in vals])), 2),
            "avg_prompt_tokens": round(float(np.mean([v["prompt_tokens"] for v in vals])), 1),
            "avg_latency_ms": round(float(np.mean([v["latency_ms"] for v in vals])), 1),
            "avg_system_prompt_chars": round(float(np.mean([v["system_prompt_chars"] for v in vals])), 1),
        }

    payload = {
        "model": model_name,
        "judge_model": judge_model,
        "prompt_mode": prompt_mode,
        "prompt_source": "system prompt.txt" if prompt_mode == "precision" else "legacy_inline",
        "locked_retriever": "RL Vanilla (Without-LAQA)",
        "total_completed": len(out_records),
        "summary": summary,
        "records": out_records,
    }
    os.makedirs(os.path.dirname(out_json), exist_ok=True)
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    # Summary CSV
    if summary:
        metrics = list(next(iter(summary.values())).keys())
        with open(out_summary_csv, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["Metric", "1-Agent (Monolithic)", "Few-Agent (4 Clusters)", "11-Agent (Specialists)"])
            for m in metrics:
                w.writerow([m, summary.get("1_agent", {}).get(m, "-"), summary.get("few_agent", {}).get(m, "-"), summary.get("11_agent", {}).get(m, "-")])

    # Side-by-side CSV
    with open(out_side_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow([
            "ID", "Category_27", "Category_11", "Complexity", "Question",
            "1Agent_Answer", "FewAgent_Answer", "11Agent_Answer",
            "1Agent_Cit", "FewAgent_Cit", "11Agent_Cit",
            "1Agent_HallucFree", "FewAgent_HallucFree", "11Agent_HallucFree",
            "1Agent_Adh", "FewAgent_Adh", "11Agent_Adh",
        ])
        for r in out_records:
            w.writerow([
                r["id"], r["category_27"], r["category_11"], r["complexity"], r["question"],
                r["1_agent"]["answer"], r["few_agent"]["answer"], r["11_agent"]["answer"],
                r["1_agent"]["citation_score"], r["few_agent"]["citation_score"], r["11_agent"]["citation_score"],
                r["1_agent"]["hallucination_free"], r["few_agent"]["hallucination_free"], r["11_agent"]["hallucination_free"],
                r["1_agent"]["rule_adherence"], r["few_agent"]["rule_adherence"], r["11_agent"]["rule_adherence"],
            ])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="llama3.2:3b")
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--judge-model", default=None)
    parser.add_argument("--no-resume", action="store_true")
    parser.add_argument("--prompt-mode", default="precision", choices=["precision", "legacy"])
    parser.add_argument("--suffix", default="_precision")
    parser.add_argument("--num-predict", type=int, default=512)
    args = parser.parse_args()
    run_benchmark(
        model_name=args.model,
        limit=args.limit,
        judge_model=args.judge_model,
        resume=not args.no_resume,
        prompt_mode=args.prompt_mode,
        suffix=args.suffix,
        num_predict=args.num_predict,
    )
