"""
Medical Fidelity Guard for RL Query Rewriter
Enforces clinical semantics: protected entity retention, negation preservation,
embedding similarity threshold, and hallucination prevention.
"""

import re
from dataclasses import dataclass, field
from typing import List, Dict, Set, Tuple, Optional, Any

# Clinical Entity Vocabularies
CANCER_TYPES = {
    "cervical": ["cervical", "cervix", "cx"],
    "ovarian": ["ovarian", "ovary", "ovaries"],
    "uterine": ["uterine", "uterus", "endometrial", "endometrium"],
    "vulvar": ["vulvar", "vulva"],
    "vaginal": ["vaginal", "vagina"],
    "fallopian": ["fallopian", "fallopian tube"],
    "gestational trophoblastic": ["gestational trophoblastic", "gtd", "gtn", "choriocarcinoma", "hydatidiform mole"],
    "breast": ["breast", "mammary"],
    "lung": ["lung", "pulmonary"],
    "colorectal": ["colon", "rectal", "colorectal", "bowel"]
}

ROMAN_TO_ARABIC = {
    "i": "1", "ia": "1a", "ib": "1b", "ic": "1c",
    "ii": "2", "iia": "2a", "iib": "2b", "iic": "2c",
    "iii": "3", "iiia": "3a", "iiib": "3b", "iiic": "3c",
    "iv": "4", "iva": "4a", "ivb": "4b", "ivc": "4c"
}

ARABIC_TO_ROMAN = {v: k for k, v in ROMAN_TO_ARABIC.items()}

STAGES = [
    r"\b(?:stage|figo)\s*(?:[1-4]|[ivx]+)[a-c]?\b",
    r"\b[1-4][a-c]\b",
    r"\b(?:early|advanced|recurrent|metastatic|localized)\b"
]

COMMON_DRUGS = [
    "cisplatin", "carboplatin", "paclitaxel", "docetaxel", "doxorubicin", "liposomal doxorubicin",
    "bevacizumab", "olaparib", "niraparib", "rucaparib", "pembrolizumab",
    "gemcitabine", "topotecan", "ifosfamide", "bleomycin", "etoposide", "methotrexate",
    "actinomycin", "cyclophosphamide", "fluorouracil", "5-fu", "leucovorin", "tamoxifen",
    "letrozole", "anastrozole", "megestrol"
]

NEGATIONS = ["no", "not", "never", "without", "none", "neither", "nor", "except"]

# Lay to Clinical Synonym Mapping
LAY_SYNONYM_MAP = {
    "chemo": "chemotherapy",
    "chemotherapy": "chemo",
    "radiation": "radiotherapy",
    "radiotherapy": "radiation",
    "radio": "radiotherapy",
    "surgery": "surgical resection",
    "op": "surgery",
    "operation": "surgical intervention",
    "belly": "abdominal",
    "stomach": "abdominal",
    "bleeding": "hemorrhage",
    "bleed": "hemorrhage",
    "lump": "tumor mass",
    "spread": "metastasis",
    "pelvis": "pelvic",
    "womb": "uterus"
}


@dataclass
class FidelityResult:
    ok: bool
    reasons: List[str] = field(default_factory=list)
    similarity_score: float = 1.0
    missing_entities: List[str] = field(default_factory=list)
    introduced_entities: List[str] = field(default_factory=list)
    missing_negations: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "ok": self.ok,
            "reasons": self.reasons,
            "similarity_score": round(self.similarity_score, 4),
            "missing_entities": self.missing_entities,
            "introduced_entities": self.introduced_entities,
            "missing_negations": self.missing_negations
        }


def extract_cancer_types(text: str) -> Set[str]:
    text_lower = text.lower()
    found = set()
    for canon, aliases in CANCER_TYPES.items():
        for alias in aliases:
            if re.search(r"\b" + re.escape(alias) + r"\b", text_lower):
                found.add(canon)
                break
    return found


def normalize_stage(stage_str: str) -> str:
    cleaned = re.sub(r"^(?:stage|figo)\s*", "", stage_str.strip().lower())
    # replace roman with arabic or vice versa
    if cleaned in ROMAN_TO_ARABIC:
        return ROMAN_TO_ARABIC[cleaned]
    return cleaned


def extract_stages(text: str) -> Set[str]:
    text_lower = text.lower()
    found = set()
    for pattern in STAGES:
        for match in re.finditer(pattern, text_lower):
            raw = match.group(0).strip()
            norm = normalize_stage(raw)
            found.add(norm)
    return found


def extract_drugs(text: str) -> Set[str]:
    text_lower = text.lower()
    found = set()
    for drug in COMMON_DRUGS:
        if re.search(r"\b" + re.escape(drug) + r"\b", text_lower):
            found.add(drug)
    return found


def extract_negations(text: str) -> Set[str]:
    text_lower = text.lower()
    found = set()
    for neg in NEGATIONS:
        if re.search(r"\b" + re.escape(neg) + r"\b", text_lower):
            found.add(neg)
    return found


def compute_token_overlap_similarity(s1: str, s2: str) -> float:
    """Fast lexical Jaccard similarity accounting for clinical synonyms and stopwords."""
    def tokenize(s: str) -> Set[str]:
        raw_tokens = re.findall(r"\b\w+\b", s.lower())
        stop = {"the", "a", "an", "is", "are", "what", "which", "how", "for", "in", "of", "to", "and", "or", "what's"}
        tokens = set()
        for t in raw_tokens:
            if t not in stop:
                tokens.add(t)
                if t in LAY_SYNONYM_MAP:
                    tokens.add(LAY_SYNONYM_MAP[t])
        return tokens

    t1 = tokenize(s1)
    t2 = tokenize(s2)
    if not t1 or not t2:
        return 0.5
    intersection = len(t1.intersection(t2))
    union = len(t1.union(t2))
    return intersection / union if union > 0 else 0.0


def check_fidelity(
    original: str,
    rewrite: str,
    similarity_threshold: float = 0.25,
    embedder: Optional[Any] = None
) -> FidelityResult:
    """
    Validates that a rewrite does not alter the clinical meaning of the original query.
    Rules:
    1. Protected cancer types in original MUST exist in rewrite.
    2. Clinical stages in original MUST exist in rewrite (normalized).
    3. Clinical drug names in original MUST exist in rewrite.
    4. Negations in original MUST be preserved (e.g., 'not' or 'without').
    5. No new ungrounded cancer types or drugs may be hallucinated in rewrite.
    6. Embedding or token similarity must meet threshold.
    """
    reasons = []
    missing_entities = []
    introduced_entities = []
    missing_negations = []

    orig_clean = original.strip().lower()
    rew_clean = rewrite.strip().lower()

    if not rew_clean:
        return FidelityResult(ok=False, reasons=["Empty rewrite produced."])

    # 1. Cancer Types Check
    orig_cancers = extract_cancer_types(orig_clean)
    rew_cancers = extract_cancer_types(rew_clean)

    for c in orig_cancers:
        if c not in rew_cancers:
            missing_entities.append(f"cancer_type:{c}")
            reasons.append(f"Dropped original cancer type: '{c}'")

    for c in rew_cancers:
        if c not in orig_cancers:
            introduced_entities.append(f"cancer_type:{c}")
            reasons.append(f"Introduced new cancer type: '{c}'")

    # 2. Stage Check
    orig_stages = extract_stages(orig_clean)
    rew_stages = extract_stages(rew_clean)
    for s in orig_stages:
        matched = False
        for rs in rew_stages:
            if s == rs or s in rs or rs in s:
                matched = True
                break
        if not matched:
            missing_entities.append(f"stage:{s}")
            reasons.append(f"Dropped clinical stage or severity: '{s}'")

    # 3. Drug Check
    orig_drugs = extract_drugs(orig_clean)
    rew_drugs = extract_drugs(rew_clean)
    for d in orig_drugs:
        if d not in rew_drugs:
            missing_entities.append(f"drug:{d}")
            reasons.append(f"Dropped drug entity: '{d}'")

    for d in rew_drugs:
        if d not in orig_drugs:
            introduced_entities.append(f"drug:{d}")
            reasons.append(f"Introduced hallucinated drug: '{d}'")

    # 4. Negation Check
    orig_negs = extract_negations(orig_clean)
    rew_negs = extract_negations(rew_clean)
    for neg in orig_negs:
        if not rew_negs:
            missing_negations.append(neg)
            reasons.append(f"Missing clinical negation '{neg}' (risk of semantic reversal)")
            break

    # 5. Semantic Similarity Check
    sim_score = 1.0
    if embedder is not None:
        try:
            emb1 = embedder.encode(original)
            emb2 = embedder.encode(rewrite)
            import numpy as np
            dot = np.dot(emb1, emb2)
            norm = (np.linalg.norm(emb1) * np.linalg.norm(emb2)) + 1e-9
            sim_score = float(dot / norm)
        except Exception:
            sim_score = compute_token_overlap_similarity(orig_clean, rew_clean)
    else:
        sim_score = compute_token_overlap_similarity(orig_clean, rew_clean)

    if sim_score < similarity_threshold:
        reasons.append(f"Semantic similarity score {sim_score:.2f} below threshold {similarity_threshold:.2f}")

    ok = len(reasons) == 0

    return FidelityResult(
        ok=ok,
        reasons=reasons,
        similarity_score=sim_score,
        missing_entities=missing_entities,
        introduced_entities=introduced_entities,
        missing_negations=missing_negations
    )
