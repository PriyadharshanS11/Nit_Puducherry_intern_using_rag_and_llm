"""
Phase 3: Supervised Warm-Up (SFT) Training
1. Builds pseudo-labels for training queries.
2. Filters pairs where the rewrite retrieves the gold chunk in top-k.
3. Fine-tunes Flan-T5 with cross-entropy loss.
4. Saves checkpoint to models/rewriter_warmup.
"""

import os
import json
import torch
from typing import List, Dict, Any, Tuple
from torch.utils.data import Dataset, DataLoader

from scripts.retrieval.run_baselines import BaselineRewriters
from scripts.retrieval.metrics import hit_at_k
from Pipeline.retrieval.retriever import ClinicalRetriever

DEFAULT_BASE_MODEL = "google/flan-t5-small"
QUERY_PREFIX = "rewrite query for clinical retrieval: "


class QueryRewriteDataset(Dataset):
    def __init__(self, pairs: List[Tuple[str, str]], tokenizer, max_input_len=128, max_target_len=64):
        self.pairs = pairs
        self.tokenizer = tokenizer
        self.max_input_len = max_input_len
        self.max_target_len = max_target_len

    def __len__(self):
        return len(self.pairs)

    def __getitem__(self, idx):
        src, tgt = self.pairs[idx]
        src_enc = self.tokenizer(
            f"{QUERY_PREFIX}{src}",
            max_length=self.max_input_len,
            padding="max_length",
            truncation=True,
            return_tensors="pt"
        )
        tgt_enc = self.tokenizer(
            tgt,
            max_length=self.max_target_len,
            padding="max_length",
            truncation=True,
            return_tensors="pt"
        )
        labels = tgt_enc.input_ids.squeeze(0)
        labels[labels == self.tokenizer.pad_token_id] = -100

        return {
            "input_ids": src_enc.input_ids.squeeze(0),
            "attention_mask": src_enc.attention_mask.squeeze(0),
            "labels": labels
        }


def prepare_verified_pseudo_labels(
    train_jsonl: str = "data/synthetic/train_queries.jsonl",
    top_k_check: int = 5,
    max_samples: int = 500,
    retriever: ClinicalRetriever = None
) -> List[Tuple[str, str]]:
    """
    Builds pseudo-labels and keeps only pairs where the rewrite retrieves
    a gold chunk in top-k (mirroring the RRR paper methodology).
    """
    if not os.path.exists(train_jsonl):
        raise FileNotFoundError(f"Training queries not found at {train_jsonl}")

    retriever = retriever or ClinicalRetriever()
    verified_pairs = []

    with open(train_jsonl, "r", encoding="utf-8") as f:
        lines = f.readlines()[:max_samples]

    for line in lines:
        if not line.strip():
            continue
        item = json.loads(line)
        raw_text = item["text"]
        gold_ids = item.get("gold_chunk_ids", [])

        # Generate candidate rewrite via clinical normalizer
        candidate_rewrite = BaselineRewriters.b1_prompted_llm(raw_text)

        # Retrieve with candidate rewrite
        resp = retriever.retrieve(candidate_rewrite, top_k=top_k_check)
        ret_ids = [c.chunk_id for c in resp.chunks]

        # Check top-k hit
        if hit_at_k(ret_ids, gold_ids, k=top_k_check) > 0.0 or len(gold_ids) == 0:
            verified_pairs.append((raw_text, candidate_rewrite))

    print(f"Verified {len(verified_pairs)} valid training pairs out of {len(lines)} candidates.")
    return verified_pairs


def train_warmup_model(
    pairs: List[Tuple[str, str]],
    base_model_name: str = DEFAULT_BASE_MODEL,
    output_dir: str = "models/rewriter_warmup",
    epochs: int = 5,
    batch_size: int = 16,
    lr: float = 3e-5
):
    from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

    os.makedirs(output_dir, exist_ok=True)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Starting Supervised Warm-Up on {device} with {len(pairs)} pairs...")

    tokenizer = AutoTokenizer.from_pretrained(base_model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(base_model_name)
    model.to(device)
    model.train()

    dataset = QueryRewriteDataset(pairs, tokenizer)
    loader = DataLoader(dataset, batch_size=batch_size, shuffle=True)
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr)

    for epoch in range(1, epochs + 1):
        total_loss = 0.0
        for batch in loader:
            input_ids = batch["input_ids"].to(device)
            attention_mask = batch["attention_mask"].to(device)
            labels = batch["labels"].to(device)

            outputs = model(input_ids=input_ids, attention_mask=attention_mask, labels=labels)
            loss = outputs.loss

            optimizer.zero_grad()
            loss.backward()
            optimizer.step()

            total_loss += loss.item()

        avg_loss = total_loss / max(1, len(loader))
        print(f"Epoch {epoch}/{epochs} — Avg Loss: {avg_loss:.4f}")

    # Save trained checkpoint
    model.save_pretrained(output_dir)
    tokenizer.save_pretrained(output_dir)
    print(f"Warm-up model successfully saved to {output_dir}")


if __name__ == "__main__":
    pairs = prepare_verified_pseudo_labels(max_samples=100)
    train_warmup_model(pairs, epochs=3, batch_size=8)
