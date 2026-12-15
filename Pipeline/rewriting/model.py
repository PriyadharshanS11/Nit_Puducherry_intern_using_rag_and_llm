"""
Seq2Seq Rewriter Model Wrapper for Flan-T5
Handles tokenization, model loading, generation, and inference.
"""

import os
import torch
from typing import List, Optional, Tuple, Any

DEFAULT_BASE_MODEL = "google/flan-t5-small"
QUERY_PREFIX = "rewrite query for clinical retrieval: "


class ClinicalQueryRewriterModel:
    """
    Encoder-Decoder rewriter based on Flan-T5.
    Converts unstructured, emotional, or code-mixed user questions
    into precise clinical search queries for ChromaDB retrieval.
    """

    def __init__(
        self,
        model_name_or_path: str = DEFAULT_BASE_MODEL,
        device: Optional[str] = None
    ):
        self.model_name_or_path = model_name_or_path
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.tokenizer = None
        self.model = None
        self.is_loaded = False

    def load_model(self):
        """Loads tokenizer and weights from Hugging Face or local checkpoint."""
        if self.is_loaded:
            return

        from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name_or_path)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(self.model_name_or_path)
        self.model.to(self.device)
        self.model.eval()
        self.is_loaded = True

    def rewrite(
        self,
        query: str,
        num_beams: int = 4,
        max_length: int = 64
    ) -> str:
        """Generates rewritten clinical query using beam search."""
        if not self.is_loaded:
            self.load_model()

        input_text = f"{QUERY_PREFIX}{query.strip()}"
        inputs = self.tokenizer(
            input_text,
            return_tensors="pt",
            max_length=128,
            truncation=True
        ).to(self.device)

        with torch.no_grad():
            outputs = self.model.generate(
                **inputs,
                max_length=max_length,
                num_beams=num_beams,
                early_stopping=True
            )

        rewritten = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return rewritten.strip()

    def rewrite_batch(
        self,
        queries: List[str],
        num_beams: int = 4,
        max_length: int = 64,
        batch_size: int = 8
    ) -> List[str]:
        """Rewrites a batch of queries."""
        if not self.is_loaded:
            self.load_model()

        results = []
        for i in range(0, len(queries), batch_size):
            batch = queries[i:i + batch_size]
            input_texts = [f"{QUERY_PREFIX}{q.strip()}" for q in batch]
            inputs = self.tokenizer(
                input_texts,
                return_tensors="pt",
                padding=True,
                max_length=128,
                truncation=True
            ).to(self.device)

            with torch.no_grad():
                outputs = self.model.generate(
                    **inputs,
                    max_length=max_length,
                    num_beams=num_beams,
                    early_stopping=True
                )

            for out in outputs:
                dec = self.tokenizer.decode(out, skip_special_tokens=True)
                results.append(dec.strip())

        return results
