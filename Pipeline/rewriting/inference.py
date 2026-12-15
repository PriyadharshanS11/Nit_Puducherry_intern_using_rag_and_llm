"""
Clinical Query Rewriter Inference Engine
Combines the trained Seq2Seq rewriter with the Medical Fidelity Guard.
Falls back safely to raw query if fidelity check fails.
"""

import os
import re
import time
from dataclasses import dataclass, asdict
from typing import Optional, Dict, Any

from Pipeline.rewriting.guard import check_fidelity, FidelityResult


def _rule_based_rewrite(query: str) -> str:
    """Rule-based clinical normalizer fallback when no RL checkpoint is loaded."""
    q = query.strip()
    q = re.sub(r"\bmeri (?:mummy|relative) ko\b", "patient with", q, flags=re.IGNORECASE)
    q = re.sub(r"\bkonsi chemo lagegi\b", "recommended chemotherapy protocol", q, flags=re.IGNORECASE)
    q = re.sub(r"\bke liye standard treatment protocol kya hota hai\b", "standard treatment protocol guidelines", q, flags=re.IGNORECASE)
    q = re.sub(r"\bkya (.+?) me recommended hai aur iske side effects kya hai\b", r"efficacy, indication, and toxicity profile of \1", q, flags=re.IGNORECASE)
    q = re.sub(r"\bdoctor ne (.+?) bataya hai (.+?) me, surgery karni chahiye ya radiation\b", r"surgical resection vs definitive radiotherapy in \1 \2", q, flags=re.IGNORECASE)
    q = re.sub(r"\bke guidelines me first-line regimen kya batate hai\b", "first-line NCCN clinical practice guidelines", q, flags=re.IGNORECASE)
    q = re.sub(r"\bI am so (?:stressed|terrified|overwhelmed)[^,]*,\s*", "", q, flags=re.IGNORECASE)
    q = re.sub(r"\bI'm crying while writing this,\s*", "", q, flags=re.IGNORECASE)
    q = re.sub(r"\bplease help me understand\b", "clinical guidelines for", q, flags=re.IGNORECASE)
    q = re.sub(r"\bplease tell me what is the recommended protocol\b", "recommended clinical protocol", q, flags=re.IGNORECASE)

    typo_map = {
        "cancr": "cancer", "cnacer": "cancer", "cerivcal": "cervical",
        "cervcal": "cervical", "ovaren": "ovarian", "ovrain": "ovarian",
        "chemotherpy": "chemotherapy", "stge": "stage", "protcol": "protocol"
    }
    for typo, fix in typo_map.items():
        q = re.sub(r"\b" + typo + r"\b", fix, q, flags=re.IGNORECASE)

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

DEFAULT_CHECKPOINT_DIRS = [
    "models/rewriter_ppo",
    "models/rewriter_warmup"
]


@dataclass
class RewriteResult:
    original_query: str
    rewritten_query: str
    effective_query: str
    fidelity_result: FidelityResult
    fallback_triggered: bool
    fallback_reason: Optional[str]
    latency_ms: float

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        d["fidelity_result"] = self.fidelity_result.to_dict()
        return d


class ClinicalQueryRewriter:
    """
    Inference interface for the RL Query Rewriter.
    Guarantees medical fidelity by screening all model outputs before retrieval.
    """

    def __init__(self, model_dir: Optional[str] = None):
        self.model_dir = model_dir
        self.model = None
        self._initialize_backend()

    def _initialize_backend(self):
        # Look for local trained weights
        target_dir = self.model_dir
        if not target_dir:
            for cand in DEFAULT_CHECKPOINT_DIRS:
                if os.path.exists(os.path.join(cand, "config.json")):
                    target_dir = cand
                    break

        if target_dir and os.path.exists(target_dir):
            try:
                from Pipeline.rewriting.model import ClinicalQueryRewriterModel
                self.model = ClinicalQueryRewriterModel(model_name_or_path=target_dir)
                self.model.load_model()
                print(f"[ClinicalQueryRewriter] Loaded trained checkpoint from {target_dir}")
            except Exception as e:
                print(f"[ClinicalQueryRewriter] Warning: Failed to load {target_dir} ({e}). Using rule-augmented rewriter.")
                self.model = None
        else:
            self.model = None

    def rewrite(self, query: str) -> RewriteResult:
        t_start = time.perf_counter()
        raw_text = query.strip()

        # Step 1: Generate Rewrite (Model or Rule Normalizer)
        raw_rewrite = ""
        if self.model and self.model.is_loaded:
            try:
                raw_rewrite = self.model.rewrite(raw_text)
            except Exception:
                raw_rewrite = _rule_based_rewrite(raw_text)
        else:
            raw_rewrite = _rule_based_rewrite(raw_text)

        # Step 2: Medical Fidelity Guard Check
        fid_res = check_fidelity(raw_text, raw_rewrite)

        # Step 3: Safety Fallback
        if not fid_res.ok or not raw_rewrite:
            effective_query = raw_text
            fallback_triggered = True
            fallback_reason = "; ".join(fid_res.reasons) if fid_res.reasons else "Empty rewrite generated."
        else:
            effective_query = raw_rewrite
            fallback_triggered = False
            fallback_reason = None

        latency = (time.perf_counter() - t_start) * 1000

        return RewriteResult(
            original_query=raw_text,
            rewritten_query=raw_rewrite,
            effective_query=effective_query,
            fidelity_result=fid_res,
            fallback_triggered=fallback_triggered,
            fallback_reason=fallback_reason,
            latency_ms=round(latency, 2)
        )
