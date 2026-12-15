"""
Runs A1 (1-Agent with Gold Chunks) and B3 (11-Agent with Oracle True Category)
using llama3.2:3b via Ollama on the 200 benchmark questions (or --limit N).
Saves incremental checkpoints to data/gold_and_oracle_diagnostics.json.
"""

import os
import sys
import json
import argparse
import numpy as np

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)
AGENT_PIPELINE_DIR = os.path.join(PROJECT_ROOT, "Pipeline", "Agent pipeline")
if AGENT_PIPELINE_DIR not in sys.path:
    sys.path.insert(0, AGENT_PIPELINE_DIR)

from topology_agents import (
    OllamaChatClient,
    MonolithicSingleAgent,
    ElevenSpecialistAgents,
    TAXONOMY_27_TO_11,
    format_evidence_for_prompt,
)
from agent_topology_benchmark import load_chunk_store, score_answer_metrics


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=200)
    parser.add_argument("--model", default="llama3.2:3b")
    args = parser.parse_args()

    b200 = json.load(open(os.path.join(PROJECT_ROOT, "data", "benchmark_results_200.json"), encoding="utf-8"))["records"][:args.limit]
    needed = set()
    for r in b200:
        for c in r.get("expected_chunks", []):
            needed.add(c["chunk_id"])
        for c in r.get("rl_vanilla_chunks", []):
            needed.add(c["chunk_id"])

    chunk_store = load_chunk_store(needed)
    client = OllamaChatClient(model=args.model, temperature=0.0, num_predict=384, timeout=180)
    agent_1 = MonolithicSingleAgent(client)
    agent_11 = ElevenSpecialistAgents(client)

    out_path = os.path.join(PROJECT_ROOT, "data", "gold_and_oracle_diagnostics.json")
    completed = {}
    if os.path.exists(out_path):
        try:
            for item in json.load(open(out_path, encoding="utf-8")).get("records", []):
                completed[item["id"]] = item
        except Exception:
            pass

    results = []
    for idx, rec in enumerate(b200, 1):
        qid = rec["id"]
        if qid in completed:
            results.append(completed[qid])
            continue

        q_text = rec["question"]
        true_cat_11 = TAXONOMY_27_TO_11.get(rec["category"], "general")
        sec_cat_11 = TAXONOMY_27_TO_11.get(rec.get("secondary_category"), None) if rec.get("is_blended") else None

        # A1: Gold chunks handed to 1-Agent
        gold_chunks = [chunk_store[c["chunk_id"]] for c in rec.get("expected_chunks", []) if c["chunk_id"] in chunk_store]
        gold_ev = format_evidence_for_prompt(gold_chunks)
        res_gold = agent_1.run(q_text, gold_ev)
        m_gold = score_answer_metrics(res_gold.answer_text, true_cat_11, gold_chunks, rec.get("expected_chunks", []), chunk_store)

        # B3: Oracle-routed 11-Agent on the locked RL Vanilla chunks
        rl_chunks = [chunk_store[c["chunk_id"]] for c in rec.get("rl_vanilla_chunks", []) if c["chunk_id"] in chunk_store]
        rl_ev = format_evidence_for_prompt(rl_chunks)
        oracle_cats = [true_cat_11]
        if sec_cat_11 and sec_cat_11 not in oracle_cats:
            oracle_cats.append(sec_cat_11)

        if len(oracle_cats) == 1:
            sys_p = agent_11.specialist_prompts[oracle_cats[0]]
            user_p = f"QUESTION: {q_text}\n\nRETRIEVED CLINICAL EVIDENCE:\n{rl_ev}\n\nProvide a specialist, grounded, empathetic response."
            r_or = client.chat(sys_p, user_p)
            ans_or = r_or["text"]
        else:
            drafts = []
            for c in oracle_cats:
                sys_p = agent_11.specialist_prompts[c]
                user_p = f"QUESTION: {q_text}\n\nRETRIEVED CLINICAL EVIDENCE:\n{rl_ev}\n\nProvide a specialist, grounded, empathetic response."
                drafts.append(client.chat(sys_p, user_p)["text"])
            merge_u = f"QUESTION: {q_text}\n\nSPECIALIST DRAFTS:\n" + "\n\n".join(drafts)
            ans_or = client.chat(agent_11.merger_prompt, merge_u)["text"]

        m_oracle = score_answer_metrics(ans_or, true_cat_11, rl_chunks, rec.get("expected_chunks", []), chunk_store)

        results.append({
            "id": qid,
            "category_11": true_cat_11,
            "oracle_cats": oracle_cats,
            "gold_1_agent": {**m_gold, "answer": res_gold.answer_text},
            "oracle_11_agent": {**m_oracle, "answer": ans_or},
        })

        if idx % 10 == 0 or idx == len(b200):
            summary = {}
            for k in ["gold_1_agent", "oracle_11_agent"]:
                vals = [x[k] for x in results]
                summary[k] = {
                    "count": len(vals),
                    "entity_recall": round(float(np.mean([v["entity_recall"] for v in vals])), 4),
                    "citation_score": round(float(np.mean([v["citation_score"] for v in vals])), 4),
                    "hallucination_free": round(float(np.mean([v["hallucination_free"] for v in vals])), 4),
                    "rule_adherence": round(float(np.mean([v["rule_adherence"] for v in vals])), 4),
                    "empathy_framing": round(float(np.mean([v["empathy_framing"] for v in vals])), 4),
                }
            with open(out_path, "w", encoding="utf-8") as f:
                json.dump({"summary": summary, "records": results}, f, indent=2, ensure_ascii=False)
            print(f"[{idx}/{len(b200)}] Gold_1A={summary['gold_1_agent']} | Oracle_11A={summary['oracle_11_agent']}", flush=True)


if __name__ == "__main__":
    main()
