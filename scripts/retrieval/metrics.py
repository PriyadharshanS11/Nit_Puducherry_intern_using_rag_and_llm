"""
Evaluation Metrics Harness for RAG Retrieval & RL Query Reformulation
Calculates: Hit@k, Recall@k, MRR, nDCG@10, and Drift Rate with Bootstrap CIs.
"""

import math
import random
from typing import List, Dict, Set, Any, Tuple, Optional
from Pipeline.rewriting.guard import FidelityResult


def hit_at_k(retrieved_ids: List[str], gold_ids: List[str], k: int) -> float:
    """Returns 1.0 if at least one gold chunk ID appears in top-k, else 0.0."""
    top_k = set(retrieved_ids[:k])
    gold_set = set(gold_ids)
    return 1.0 if len(top_k.intersection(gold_set)) > 0 else 0.0


def recall_at_k(retrieved_ids: List[str], gold_ids: List[str], k: int) -> float:
    """Returns fraction of gold chunk IDs retrieved in top-k."""
    if not gold_ids:
        return 0.0
    top_k = set(retrieved_ids[:k])
    gold_set = set(gold_ids)
    return len(top_k.intersection(gold_set)) / len(gold_set)


def mrr(retrieved_ids: List[str], gold_ids: List[str]) -> float:
    """Mean Reciprocal Rank: reciprocal of the rank of the first relevant chunk."""
    gold_set = set(gold_ids)
    for idx, doc_id in enumerate(retrieved_ids, start=1):
        if doc_id in gold_set:
            return 1.0 / idx
    return 0.0


def ndcg_at_k(retrieved_ids: List[str], gold_ids: List[str], k: int = 10) -> float:
    """Normalized Discounted Cumulative Gain at rank k (binary relevance)."""
    if not gold_ids:
        return 0.0
    gold_set = set(gold_ids)
    top_k = retrieved_ids[:k]

    dcg = 0.0
    for idx, doc_id in enumerate(top_k, start=1):
        if doc_id in gold_set:
            dcg += 1.0 / math.log2(idx + 1)

    ideal_hits = min(len(gold_ids), k)
    idcg = sum(1.0 / math.log2(i + 1) for i in range(1, ideal_hits + 1))
    return (dcg / idcg) if idcg > 0.0 else 0.0


def compute_drift_rate(fidelity_results: List[FidelityResult]) -> float:
    """Fraction of query rewrites that failed the medical fidelity check."""
    if not fidelity_results:
        return 0.0
    failed = sum(1 for r in fidelity_results if not r.ok)
    return failed / len(fidelity_results)


def bootstrap_ci(
    values: List[float],
    n_bootstraps: int = 500,
    confidence_level: float = 0.95,
    seed: int = 42
) -> Tuple[float, float, float]:
    """
    Computes bootstrap mean and confidence interval (low, high).
    Returns: (mean, ci_low, ci_high)
    """
    if not values:
        return (0.0, 0.0, 0.0)
    n = len(values)
    mean_val = sum(values) / n
    if n == 1:
        return (mean_val, mean_val, mean_val)

    rng = random.Random(seed)
    boot_means = []
    for _ in range(n_bootstraps):
        sample = [values[rng.randint(0, n - 1)] for _ in range(n)]
        boot_means.append(sum(sample) / n)

    boot_means.sort()
    lower_idx = int((1.0 - confidence_level) / 2.0 * n_bootstraps)
    upper_idx = int((1.0 + confidence_level) / 2.0 * n_bootstraps)
    ci_low = boot_means[max(0, lower_idx)]
    ci_high = boot_means[min(n_bootstraps - 1, upper_idx)]

    return (mean_val, ci_low, ci_high)


def evaluate_query_set(
    eval_records: List[Dict[str, Any]],
    k_list: Tuple[int, ...] = (1, 3, 5, 10)
) -> Dict[str, Any]:
    """
    Evaluates a list of records with format:
    {
        "query_id": str,
        "variant_type": str,
        "retrieved_ids": List[str],
        "gold_ids": List[str],
        "fidelity_result": Optional[FidelityResult]
    }
    Returns dictionary with metrics overall and broken down by variant_type.
    """
    overall_hits = {k: [] for k in k_list}
    overall_recalls = {k: [] for k in k_list}
    overall_mrr = []
    overall_ndcg = []
    overall_fidelity = []

    per_variant: Dict[str, Dict[str, List[float]]] = {}

    for rec in eval_records:
        ret_ids = rec.get("retrieved_ids", [])
        gold_ids = rec.get("gold_ids", [])
        variant = rec.get("variant_type", "clean_english")

        if variant not in per_variant:
            per_variant[variant] = {
                "mrr": [],
                "ndcg@10": [],
                **{f"hit@{k}": [] for k in k_list},
                **{f"recall@{k}": [] for k in k_list}
            }

        curr_mrr = mrr(ret_ids, gold_ids)
        curr_ndcg = ndcg_at_k(ret_ids, gold_ids, k=10)
        overall_mrr.append(curr_mrr)
        overall_ndcg.append(curr_ndcg)
        per_variant[variant]["mrr"].append(curr_mrr)
        per_variant[variant]["ndcg@10"].append(curr_ndcg)

        for k in k_list:
            h = hit_at_k(ret_ids, gold_ids, k)
            r = recall_at_k(ret_ids, gold_ids, k)
            overall_hits[k].append(h)
            overall_recalls[k].append(r)
            per_variant[variant][f"hit@{k}"].append(h)
            per_variant[variant][f"recall@{k}"].append(r)

        if "fidelity_result" in rec and rec["fidelity_result"]:
            overall_fidelity.append(rec["fidelity_result"])

    summary = {
        "total_queries": len(eval_records),
        "overall": {
            "mrr": bootstrap_ci(overall_mrr),
            "ndcg@10": bootstrap_ci(overall_ndcg),
            "drift_rate": compute_drift_rate(overall_fidelity),
            **{f"hit@{k}": bootstrap_ci(overall_hits[k]) for k in k_list},
            **{f"recall@{k}": bootstrap_ci(overall_recalls[k]) for k in k_list}
        },
        "by_variant": {}
    }

    for variant, metrics in per_variant.items():
        summary["by_variant"][variant] = {
            "count": len(metrics["mrr"]),
            "mrr": bootstrap_ci(metrics["mrr"])[0],
            "ndcg@10": bootstrap_ci(metrics["ndcg@10"])[0],
            **{f"hit@{k}": bootstrap_ci(metrics[f"hit@{k}"])[0] for k in k_list}
        }

    return summary
