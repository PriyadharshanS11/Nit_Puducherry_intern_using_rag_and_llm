"""
Synthetic Query Generator and Document-Level Dataset Splitter
Generates patient-style cancer questions across 5 variants:
(a) clean English, (b) typos/misspellings, (c) Hinglish code-mixed,
(d) emotional/rambling, (e) lay terms.
Enforces strict document-level splitting to prevent train/test leakage.
"""

import os
import re
import csv
import json
import random
from typing import List, Dict, Any, Tuple, Set


# Typo perturbation rules
def apply_typos(text: str, typo_rate: float = 0.25) -> str:
    words = text.split()
    new_words = []
    typo_dict = {
        "cancer": ["cancr", "cnacer", "caner"],
        "cervical": ["cervcal", "cerivcal", "cervicall"],
        "ovarian": ["ovarien", "ovrain", "ovaran"],
        "chemotherapy": ["chemotherpy", "chemothreapy", "chemo theraphy"],
        "radiation": ["radation", "radiaton", "radiatn"],
        "treatment": ["treatmnt", "treament", "tretment"],
        "cisplatin": ["cispatin", "cisplatn", "cisplatine"],
        "stage": ["stge", "stgae", "satge"],
        "symptoms": ["symtoms", "symptms", "sympotms"],
        "endometrial": ["endometral", "endometril", "endometrail"],
        "protocol": ["protcol", "protocall", "protocal"]
    }
    for w in words:
        w_lower = re.sub(r"[^\w]", "", w.lower())
        if w_lower in typo_dict and random.random() < 0.8:
            rep = random.choice(typo_dict[w_lower])
            new_words.append(w.lower().replace(w_lower, rep))
        elif len(w) > 5 and random.random() < typo_rate:
            # swap two adjacent characters
            idx = random.randint(1, len(w) - 3)
            chars = list(w)
            chars[idx], chars[idx + 1] = chars[idx + 1], chars[idx]
            new_words.append("".join(chars))
        else:
            new_words.append(w)
    return " ".join(new_words)


# Hinglish / Code-mixed templates
HINGLISH_TEMPLATES = [
    "{cancer} ke liye standard treatment protocol kya hota hai?",
    "meri relative ko {stage} {cancer} detect hua hai konsi chemo lagegi?",
    "kya {drug} {cancer} me recommended hai aur iske side effects kya hai?",
    "doctor ne {stage} bataya hai {cancer} me, surgery karni chahiye ya radiation?",
    "{cancer} ke guidelines me first-line regimen kya batate hai?",
    "{stage} {cancer} me recovery ke chances aur main symptoms kya hote hai?"
]

# Emotional / Rambling templates
EMOTIONAL_TEMPLATES = [
    "I am so stressed and overwhelmed, doctor said it's {stage} {cancer}, please tell me what is the recommended protocol and will {drug} work?",
    "We are so terrified after the diagnosis of {cancer}, please help me understand what treatment guidelines exist for {stage}.",
    "My mother was just diagnosed with {stage} {cancer} and we cannot sleep, what does standard guideline recommend for this?",
    "I'm crying while writing this, need urgent advice on {cancer} treatment options and if surgery or chemo is first."
]

# Lay terms mapping
LAY_REPLACEMENTS = {
    "cervical cancer": "womb neck cancer",
    "cervix": "neck of the womb",
    "ovarian cancer": "ovary cancer",
    "endometrial cancer": "uterine lining cancer",
    "chemotherapy": "cancer drip medication",
    "chemoradiotherapy": "chemo plus radiation",
    "radiotherapy": "radiation rays",
    "resection": "surgical removal",
    "hysterectomy": "womb removal operation",
    "neoadjuvant": "treatment before main surgery",
    "metastatic": "cancer that spread"
}

def apply_lay_terms(text: str) -> str:
    res = text.lower()
    for formal, lay in LAY_REPLACEMENTS.items():
        res = re.sub(r"\b" + re.escape(formal) + r"\b", lay, res)
    return res


def partition_documents(
    doc_list: List[str],
    train_ratio: float = 0.70,
    dev_ratio: float = 0.15,
    seed: int = 42
) -> Dict[str, str]:
    """
    Deterministically assigns each document to train, dev, or test split.
    Guarantees document-level isolation (zero chunk leakage).
    """
    sorted_docs = sorted(list(set(doc_list)))
    rng = random.Random(seed)
    rng.shuffle(sorted_docs)

    n = len(sorted_docs)
    n_train = int(n * train_ratio)
    n_dev = int(n * dev_ratio)

    doc_to_split = {}
    for i, doc in enumerate(sorted_docs):
        if i < n_train:
            doc_to_split[doc] = "train"
        elif i < n_train + n_dev:
            doc_to_split[doc] = "dev"
        else:
            doc_to_split[doc] = "test"

    return doc_to_split


def build_synthetic_queries_from_catalog(
    catalog_path: str,
    output_dir: str = "data/synthetic",
    max_chunks_per_doc: int = 15,
    seed: int = 42
) -> Dict[str, Any]:
    """
    Reads metadata catalog, splits documents, and synthesizes 5 variants per chunk.
    Outputs: train_queries.jsonl, dev_queries.jsonl, test_queries.jsonl, review_sample_100.csv
    """
    os.makedirs(output_dir, exist_ok=True)
    random.seed(seed)

    if not os.path.exists(catalog_path):
        raise FileNotFoundError(f"Catalog not found at {catalog_path}")

    chunks_by_doc: Dict[str, List[Dict[str, Any]]] = {}

    with open(catalog_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            doc = row.get("Source_Document", "Unknown")
            if doc not in chunks_by_doc:
                chunks_by_doc[doc] = []
            chunks_by_doc[doc].append(row)

    docs = list(chunks_by_doc.keys())
    doc_splits = partition_documents(docs, seed=seed)

    split_queries: Dict[str, List[Dict[str, Any]]] = {"train": [], "dev": [], "test": []}
    query_counter = 0

    for doc, chunk_list in chunks_by_doc.items():
        split = doc_splits[doc]
        sampled_chunks = chunk_list[:max_chunks_per_doc]

        for chunk in sampled_chunks:
            cid = chunk.get("Chunk_ID", "")
            cancer = chunk.get("Cancer_Type", "Gynecological Cancer")
            stage = chunk.get("Clinical_Stage", "Not Specified")
            if stage in ["Not Specified", "Unknown"]:
                stage = "locally advanced"
            drug = chunk.get("Drugs_Mentioned", "Cisplatin")
            if drug in ["None", "not specified"]:
                drug = "standard systemic therapy"

            raw_questions = chunk.get("Questions_Answered", "")
            base_q = ""
            if "||" in raw_questions:
                base_q = raw_questions.split("||")[0].strip()
            elif raw_questions:
                base_q = raw_questions.strip()
            else:
                base_q = f"What is the recommended clinical management for {stage} {cancer}?"

            # Generate 5 variants
            # 1. Clean English
            query_counter += 1
            split_queries[split].append({
                "query_id": f"SYN-{query_counter:05d}",
                "text": base_q,
                "variant_type": "clean_english",
                "language_mix": "en",
                "source_doc": doc,
                "gold_chunk_ids": [cid],
                "split": split
            })

            # 2. Typos / Misspellings
            query_counter += 1
            split_queries[split].append({
                "query_id": f"SYN-{query_counter:05d}",
                "text": apply_typos(base_q),
                "variant_type": "misspelled",
                "language_mix": "en_typo",
                "source_doc": doc,
                "gold_chunk_ids": [cid],
                "split": split
            })

            # 3. Hinglish code-mixed
            query_counter += 1
            h_tmpl = random.choice(HINGLISH_TEMPLATES)
            hinglish_q = h_tmpl.format(cancer=cancer.lower(), stage=stage.lower(), drug=drug)
            split_queries[split].append({
                "query_id": f"SYN-{query_counter:05d}",
                "text": hinglish_q,
                "variant_type": "code_mixed",
                "language_mix": "hi_en",
                "source_doc": doc,
                "gold_chunk_ids": [cid],
                "split": split
            })

            # 4. Emotional / Rambling
            query_counter += 1
            e_tmpl = random.choice(EMOTIONAL_TEMPLATES)
            emotional_q = e_tmpl.format(cancer=cancer.lower(), stage=stage.lower(), drug=drug)
            split_queries[split].append({
                "query_id": f"SYN-{query_counter:05d}",
                "text": emotional_q,
                "variant_type": "emotional",
                "language_mix": "en_emotional",
                "source_doc": doc,
                "gold_chunk_ids": [cid],
                "split": split
            })

            # 5. Lay terms
            query_counter += 1
            split_queries[split].append({
                "query_id": f"SYN-{query_counter:05d}",
                "text": apply_lay_terms(base_q),
                "variant_type": "lay_terms",
                "language_mix": "en_lay",
                "source_doc": doc,
                "gold_chunk_ids": [cid],
                "split": split
            })

    # Save to JSONL files
    summary = {}
    for split_name, q_list in split_queries.items():
        out_file = os.path.join(output_dir, f"{split_name}_queries.jsonl")
        with open(out_file, "w", encoding="utf-8") as out_f:
            for item in q_list:
                out_f.write(json.dumps(item) + "\n")
        summary[split_name] = len(q_list)

    # Export 100 random review samples to CSV
    all_queries = []
    for q_list in split_queries.values():
        all_queries.extend(q_list)

    sample_100 = random.sample(all_queries, min(100, len(all_queries)))
    csv_file = os.path.join(output_dir, "review_sample_100.csv")
    with open(csv_file, "w", encoding="utf-8", newline="") as cf:
        writer = csv.DictWriter(cf, fieldnames=["query_id", "variant_type", "language_mix", "split", "source_doc", "text", "gold_chunk_ids"])
        writer.writeheader()
        for s in sample_100:
            writer.writerow({
                "query_id": s["query_id"],
                "variant_type": s["variant_type"],
                "language_mix": s["language_mix"],
                "split": s["split"],
                "source_doc": s["source_doc"],
                "text": s["text"],
                "gold_chunk_ids": ";".join(s["gold_chunk_ids"])
            })

    return {
        "summary": summary,
        "total_generated": len(all_queries),
        "doc_splits_count": {
            "train_docs": sum(1 for s in doc_splits.values() if s == "train"),
            "dev_docs": sum(1 for s in doc_splits.values() if s == "dev"),
            "test_docs": sum(1 for s in doc_splits.values() if s == "test")
        },
        "review_sample_path": csv_file
    }


if __name__ == "__main__":
    catalog = "02_Agentic_Chunks_Metadata/ONLY_METADATA_CATALOG.csv"
    res = build_synthetic_queries_from_catalog(catalog)
    print("Synthetic Query Generation Complete:")
    print(json.dumps(res, indent=2))
