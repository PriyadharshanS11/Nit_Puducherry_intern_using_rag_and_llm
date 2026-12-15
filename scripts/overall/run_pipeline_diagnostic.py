"""
200Q Pipeline Diagnostic (Retrieval Depth + Rewriter Impact + Failure Buckets + Headroom)
Outputs:
  - benchmarks/pipeline_diagnostic_200.json
  - benchmarks/failure_buckets_200.csv
  - benchmarks/BENCHMARK_REPORT.md
"""

import os
import sys
import csv
import json
import time
from collections import Counter, defaultdict
from typing import Dict, List, Any

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from Pipeline.rewriting.inference import ClinicalQueryRewriter
from Pipeline.retrieval.retriever import ClinicalRetriever
from Pipeline.retrieval.rrf_fusion import DualQueryRRFRetriever
from scripts.retrieval.benchmark_data_200 import get_all_benchmark_200_questions
from scripts.retrieval.metrics import recall_at_k, hit_at_k, mrr, bootstrap_ci

OUT_DIR = os.path.join(ROOT, "benchmarks")
AGENT_BENCH_JSON = os.path.join(ROOT, "data", "agent_topology_benchmark_200.json")
GOLD_ORACLE_JSON = os.path.join(ROOT, "data", "gold_and_oracle_diagnostics.json")


def _load_by_id(path: str) -> Dict[str, Dict[str, Any]]:
    if not os.path.exists(path):
        return {}
    data = json.load(open(path, "r", encoding="utf-8"))
    return {r["id"]: r for r in data.get("records", [])}


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    questions = get_all_benchmark_200_questions()
    agent_records = _load_by_id(AGENT_BENCH_JSON)
    gold_records = _load_by_id(GOLD_ORACLE_JSON)

    rewriter = ClinicalQueryRewriter()
    retriever = ClinicalRetriever()
    rrf = DualQueryRRFRetriever(base_retriever=retriever)

    depths = [5, 10, 20, 50]
    modes = ("raw", "rewritten", "rl_rrf")
    metrics_acc = {
        m: {f"recall@{k}": [] for k in depths} | {f"hit@{k}": [] for k in depths} | {"mrr": []}
        for m in modes
    }

    rewrite_latencies = []
    retrieval_latencies = []
    fallback_count = 0

    bucket_counts = Counter()
    ret_sub_counts = Counter()
    by_cat11 = defaultdict(Counter)
    by_tier = defaultdict(Counter)

    per_question_rows = []

    print(f"Running 200Q pipeline diagnostic across {len(questions)} questions...", flush=True)
    t_all = time.perf_counter()

    for idx, q_obj in enumerate(questions, 1):
        qid = q_obj["id"]
        query = q_obj["question"]
        gold_ids = [c["chunk_id"] for c in q_obj["expected_chunks"]]

        # 1. Rewrite + Guard
        rw = rewriter.rewrite(query)
        rewrite_latencies.append(rw.latency_ms)
        if rw.fallback_triggered:
            fallback_count += 1

        # 2. Retrieve top-50 for Raw, Rewritten, and RRF
        t_ret0 = time.perf_counter()
        raw_50 = [c.chunk_id for c in retriever.retrieve_by_text(query, top_k=50).chunks]
        rew_50 = [c.chunk_id for c in retriever.retrieve_by_text(rw.effective_query, top_k=50).chunks]
        rrf_50 = [c.chunk_id for c in rrf.retrieve_fused(query, rw.effective_query, top_k=50, candidate_pool=50).chunks]
        retrieval_latencies.append((time.perf_counter() - t_ret0) * 1000)

        for mode_name, ranked in (("raw", raw_50), ("rewritten", rew_50), ("rl_rrf", rrf_50)):
            for k in depths:
                metrics_acc[mode_name][f"recall@{k}"].append(recall_at_k(ranked, gold_ids, k))
                metrics_acc[mode_name][f"hit@{k}"].append(hit_at_k(ranked, gold_ids, k))
            metrics_acc[mode_name]["mrr"].append(mrr(ranked, gold_ids))

        # 3. Per-question failure bucket (using RL RRF top-5 + Run A 1_agent + Run B gold_1_agent)
        gold_in_top5 = hit_at_k(rrf_50, gold_ids, 5) > 0
        gold_in_top50 = hit_at_k(rrf_50, gold_ids, 50) > 0
        raw_in_top5 = hit_at_k(raw_50, gold_ids, 5) > 0

        a_rec = agent_records.get(qid, {})
        g_rec = gold_records.get(qid, {})
        a_1 = a_rec.get("1_agent", {})
        g_1 = g_rec.get("gold_1_agent", {})

        cat11 = a_rec.get("category_11") or q_obj.get("category", "unknown")
        tier = a_rec.get("complexity") or q_obj.get("complexity_tier", "unknown")

        a_recall = float(a_1.get("entity_recall", 0.0))
        a_cite = float(a_1.get("citation_score", 0.0))
        a_halluc_free = bool(a_1.get("hallucination_free", True))
        g_recall = float(g_1.get("entity_recall", 0.0))

        sub_bucket = ""
        if not gold_in_top5:
            bucket = "RETRIEVAL_FAIL"
            if raw_in_top5:
                sub_bucket = "rewriter_problem"
            elif gold_in_top50:
                sub_bucket = "ranking_problem"
            else:
                sub_bucket = "recall_problem"
            ret_sub_counts[sub_bucket] += 1
        else:
            answer_correct = a_recall >= 0.70 and a_halluc_free
            if not answer_correct:
                gold_correct = g_recall >= 0.70
                bucket = "DISTRACTION" if gold_correct else "GENERATION_FAIL"
            else:
                if a_cite < 0.50:
                    bucket = "CITATION_FAIL"
                else:
                    bucket = "PASS"

        bucket_counts[bucket] += 1
        by_cat11[cat11][bucket] += 1
        by_tier[tier][bucket] += 1

        per_question_rows.append({
            "id": qid,
            "category_11": cat11,
            "tier": tier,
            "gold_in_top5_rrf": gold_in_top5,
            "gold_in_top50_rrf": gold_in_top50,
            "gold_in_top5_raw": raw_in_top5,
            "fallback_triggered": rw.fallback_triggered,
            "a1_entity_recall": round(a_recall, 4),
            "a1_citation_score": round(a_cite, 4),
            "g1_entity_recall": round(g_recall, 4),
            "bucket": bucket,
            "retrieval_sub_bucket": sub_bucket,
        })

        if idx % 50 == 0:
            print(f"  Processed {idx}/{len(questions)}...", flush=True)

    # Summarize retrieval metrics + bootstrap 95% CIs
    retrieval_summary = {}
    for m in modes:
        retrieval_summary[m] = {}
        for metric_name, vals in metrics_acc[m].items():
            mean_val, lo, hi = bootstrap_ci(vals, n_bootstraps=1000, seed=42)
            retrieval_summary[m][metric_name] = {
                "mean": round(mean_val, 4),
                "ci95_low": round(lo, 4),
                "ci95_high": round(hi, 4),
            }

    # Headroom (B - A on entity_recall & hallucination_free)
    a1_recalls = [agent_records[q["id"]]["1_agent"]["entity_recall"] for q in questions if q["id"] in agent_records]
    g1_recalls = [gold_records[q["id"]]["gold_1_agent"]["entity_recall"] for q in questions if q["id"] in gold_records]
    a1_mean, a1_lo, a1_hi = bootstrap_ci(a1_recalls, n_bootstraps=1000, seed=42)
    g1_mean, g1_lo, g1_hi = bootstrap_ci(g1_recalls, n_bootstraps=1000, seed=42)

    elapsed_s = round(time.perf_counter() - t_all, 2)

    report = {
        "total_questions": len(questions),
        "elapsed_seconds": elapsed_s,
        "rewriter": {
            "fallback_count": fallback_count,
            "fallback_rate": round(fallback_count / len(questions), 4),
            "avg_rewrite_ms": round(sum(rewrite_latencies) / len(rewrite_latencies), 2),
        },
        "retrieval": {
            "avg_3mode_top50_ms": round(sum(retrieval_latencies) / len(retrieval_latencies), 2),
            "modes": retrieval_summary,
        },
        "headroom_1_agent": {
            "run_a_current_entity_recall": {"mean": round(a1_mean, 4), "ci95": [round(a1_lo, 4), round(a1_hi, 4)]},
            "run_b_gold_chunks_entity_recall": {"mean": round(g1_mean, 4), "ci95": [round(g1_lo, 4), round(g1_hi, 4)]},
            "retrieval_headroom_B_minus_A": round(g1_mean - a1_mean, 4),
        },
        "failure_buckets": dict(bucket_counts),
        "retrieval_fail_sub_buckets": dict(ret_sub_counts),
        "by_category_11": {k: dict(v) for k, v in sorted(by_cat11.items())},
        "by_tier": {k: dict(v) for k, v in sorted(by_tier.items())},
        "records": per_question_rows,
    }

    json_path = os.path.join(OUT_DIR, "pipeline_diagnostic_200.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    csv_path = os.path.join(OUT_DIR, "failure_buckets_200.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(per_question_rows[0].keys()))
        writer.writeheader()
        writer.writerows(per_question_rows)

    # Markdown report
    rrf_m = retrieval_summary["rl_rrf"]
    raw_m = retrieval_summary["raw"]
    rew_m = retrieval_summary["rewritten"]

    md_lines = [
        "# 200-Question Pipeline Diagnostic Report",
        "",
        "## What Was Asked",
        "- Diagnose the RL Vanilla pipeline (`Pipeline/rewriting/` → `Pipeline/retrieval/` → `Pipeline/Agent pipeline/`) across all 200 oncology benchmark questions using local Ollama (`llama3.2:3b`) outputs.",
        "- Measure multi-depth retrieval (`Recall@5, @10, @20, @50` and `MRR`) for **Raw**, **Rewritten**, and **RL RRF**.",
        "- Quantify **Retrieval Headroom (`Run B - Run A`)** and classify all 200 questions into mutually exclusive failure buckets.",
        "",
        "## 1. Retrieval Depth Diagnosis (200Q, 95% Bootstrap CI)",
        "| Mode | Recall@5 | Recall@10 | Recall@20 | Recall@50 | Hit@5 | Hit@50 | MRR |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
        f"| Raw Query | {raw_m['recall@5']['mean']:.4f} | {raw_m['recall@10']['mean']:.4f} | {raw_m['recall@20']['mean']:.4f} | {raw_m['recall@50']['mean']:.4f} | {raw_m['hit@5']['mean']:.4f} | {raw_m['hit@50']['mean']:.4f} | {raw_m['mrr']['mean']:.4f} |",
        f"| Rewritten Only | {rew_m['recall@5']['mean']:.4f} | {rew_m['recall@10']['mean']:.4f} | {rew_m['recall@20']['mean']:.4f} | {rew_m['recall@50']['mean']:.4f} | {rew_m['hit@5']['mean']:.4f} | {rew_m['hit@50']['mean']:.4f} | {rew_m['mrr']['mean']:.4f} |",
        f"| RL Vanilla (RRF) | {rrf_m['recall@5']['mean']:.4f} | {rrf_m['recall@10']['mean']:.4f} | {rrf_m['recall@20']['mean']:.4f} | {rrf_m['recall@50']['mean']:.4f} | {rrf_m['hit@5']['mean']:.4f} | {rrf_m['hit@50']['mean']:.4f} | {rrf_m['mrr']['mean']:.4f} |",
        "",
        f"- **Fidelity Guard Fallback Rate:** {fallback_count}/200 ({fallback_count/len(questions)*100:.1f}%)",
        f"- **Avg Rewrite Latency:** {report['rewriter']['avg_rewrite_ms']:.2f} ms/query",
        "",
        "## 2. Headroom (Ollama `llama3.2:3b`, 1-Agent)",
        f"- **Run A (Current RL Vanilla Retrieval):** `{a1_mean:.4f}` (95% CI: `[{a1_lo:.4f}, {a1_hi:.4f}]`)",
        f"- **Run B (Gold Chunks Oracle):** `{g1_mean:.4f}` (95% CI: `[{g1_lo:.4f}, {g1_hi:.4f}]`)",
        f"- **Retrieval Headroom (B - A):** `+{g1_mean - a1_mean:.4f}`",
        "",
        "## 3. Per-Question Failure Buckets (200 Questions)",
    ]
    for b, cnt in bucket_counts.most_common():
        md_lines.append(f"- **{b}**: {cnt} ({cnt/len(questions)*100:.1f}%)")
    if ret_sub_counts:
        md_lines.append("")
        md_lines.append("### Retrieval Fail Breakdown")
        for sb, cnt in ret_sub_counts.most_common():
            md_lines.append(f"- **{sb}**: {cnt}")

    md_path = os.path.join(OUT_DIR, "BENCHMARK_REPORT.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines) + "\n")

    print(f"Done in {elapsed_s}s! Saved to {OUT_DIR}", flush=True)


if __name__ == "__main__":
    main()
