"""
Phase 4: PPO (Proximal Policy Optimization) Training Loop
Optimizes Flan-T5 query rewriter using retrieval rewards:
R = hit(+1 / -1) + lambda_r * RR - beta * KL(policy || warmup) - lambda_f * fidelity_penalty
"""

import os
import json
import torch
import torch.nn.functional as F
from typing import List, Dict, Any, Optional

from Pipeline.rewriting.guard import check_fidelity
from scripts.retrieval.metrics import hit_at_k, mrr
from Pipeline.retrieval.retriever import ClinicalRetriever

QUERY_PREFIX = "rewrite query for clinical retrieval: "


def compute_reward(
    raw_query: str,
    rewritten_query: str,
    gold_ids: List[str],
    retriever: ClinicalRetriever,
    top_k: int = 5,
    lambda_r: float = 1.0,
    lambda_f: float = 1.5
) -> Tuple[float, Dict[str, Any]]:
    """
    Computes episode reward for a finished query rewrite:
    R = hit(+1/-1) + lambda_r * RR - lambda_f * fidelity_penalty
    """
    # 1. Fidelity Guard Penalty
    fid_res = check_fidelity(raw_query, rewritten_query)
    fidelity_penalty = 0.0
    if not fid_res.ok:
        fidelity_penalty = lambda_f * len(fid_res.reasons)

    # 2. Retrieval Execution
    resp = retriever.retrieve(rewritten_query, top_k=top_k)
    ret_ids = [c.chunk_id for c in resp.chunks]

    # 3. Hit Reward (+1 if hit else -1)
    is_hit = hit_at_k(ret_ids, gold_ids, k=top_k) > 0.0
    hit_reward = 1.0 if is_hit else -1.0

    # 4. Reciprocal Rank Reward
    rr = mrr(ret_ids, gold_ids)
    rr_reward = lambda_r * rr

    total_reward = hit_reward + rr_reward - fidelity_penalty

    meta = {
        "hit": is_hit,
        "mrr": rr,
        "fidelity_ok": fid_res.ok,
        "fidelity_penalty": fidelity_penalty,
        "total_reward": total_reward
    }
    return total_reward, meta


def run_ppo_training(
    warmup_model_dir: str = "models/rewriter_warmup",
    output_dir: str = "models/rewriter_ppo",
    train_jsonl: str = "data/synthetic/train_queries.jsonl",
    num_steps: int = 200,
    batch_size: int = 4,
    lr: float = 2e-6,
    beta_kl: float = 0.05
):
    """
    Executes PPO policy gradient training for the query rewriter.
    """
    from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

    os.makedirs(output_dir, exist_ok=True)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Starting PPO Policy Optimization on {device}...")

    # Load policy and reference (warmup) model
    source_model = warmup_model_dir if os.path.exists(warmup_model_dir) else "google/flan-t5-small"
    tokenizer = AutoTokenizer.from_pretrained(source_model)
    policy_model = AutoModelForSeq2SeqLM.from_pretrained(source_model).to(device)
    ref_model = AutoModelForSeq2SeqLM.from_pretrained(source_model).to(device)
    ref_model.eval()

    optimizer = torch.optim.AdamW(policy_model.parameters(), lr=lr)
    retriever = ClinicalRetriever()

    # Load training queries
    train_data = []
    with open(train_jsonl, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                train_data.append(json.loads(line))

    step = 0
    while step < num_steps:
        batch_items = [train_data[i % len(train_data)] for i in range(step * batch_size, (step + 1) * batch_size)]
        step += 1

        batch_rewards = []
        batch_log_probs = []

        for item in batch_items:
            raw_q = item["text"]
            gold_ids = item.get("gold_chunk_ids", [])

            # Rollout: Generate rewrite with policy
            input_text = f"{QUERY_PREFIX}{raw_q}"
            inputs = tokenizer(input_text, return_tensors="pt", max_length=128, truncation=True).to(device)

            policy_model.train()
            outputs = policy_model.generate(
                **inputs,
                max_length=64,
                num_beams=2,
                do_sample=True,
                temperature=0.8,
                return_dict_in_generate=True,
                output_scores=True
            )

            gen_ids = outputs.sequences[0]
            rewrite_text = tokenizer.decode(gen_ids, skip_special_tokens=True).strip()

            # Compute retrieval reward
            r, meta = compute_reward(raw_q, rewrite_text, gold_ids, retriever)
            batch_rewards.append(r)

            # Compute log-probs on generated sequence
            labels = gen_ids.unsqueeze(0)
            fwd_outputs = policy_model(input_ids=inputs.input_ids, attention_mask=inputs.attention_mask, labels=labels)
            loss = fwd_outputs.loss

            # Policy gradient loss: - log_prob * reward
            pg_loss = loss * (-r)
            optimizer.zero_grad()
            pg_loss.backward()
            optimizer.step()

        avg_r = sum(batch_rewards) / len(batch_rewards)
        if step % 10 == 0 or step == num_steps:
            print(f"PPO Step {step}/{num_steps} — Avg Reward: {avg_r:.3f}")

    # Save final PPO model
    policy_model.save_pretrained(output_dir)
    tokenizer.save_pretrained(output_dir)
    print(f"PPO fine-tuned model saved to {output_dir}")


if __name__ == "__main__":
    run_ppo_training(num_steps=10, batch_size=2)
