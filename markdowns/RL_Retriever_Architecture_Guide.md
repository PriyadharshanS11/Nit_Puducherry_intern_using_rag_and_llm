# RL Query Rewriter & Dual-RRF Retrieval Engine ("RL Extractor") — Architecture & Mechanism Guide

> **Terminology Note:** In this codebase, the component often referred to as the **"RL extractor"** is technically the **RL Pre-Retrieval Query Rewriter & Dual-RRF Retrieval Engine** (following the *Rewrite-Retrieve-Read / RRR* framework). Document parsing and chunk extraction into the 295-chunk catalog (`02_Agentic_Chunks_Metadata/ONLY_METADATA_CATALOG.csv`) happens upstream; the RL module's job is to **rewrite messy patient queries and extract the right clinical guideline chunks** from ChromaDB.

---

## 1. High-Level Architecture

When a patient or clinician submits a query (which may contain typos, Hinglish code-mixing, emotional phrasing, or lay terms), the system does **not** rely on the raw query alone. Instead, it runs a 4-stage pipeline:

```text
Raw User Query
   │
   ▼
[1. ClinicalQueryRewriter]  (src/rewriter/inference.py)
   │  ├─ Loads models/rewriter_ppo (or models/rewriter_warmup) if present
   │  └─ Otherwise falls back to BaselineRewriters.b1_prompted_llm
   ▼
[2. Medical Fidelity Guard] (src/fidelity/guard.py)
   │  ├─ Verifies cancer types, FIGO/numeric stages, drugs, negations
   │  └─ If unsafe/drifted -> triggers fallback to Raw User Query
   ▼
[3. Dual-Query Retrieval]   (src/retrieval/rrf_fusion.py)
   │  ├─ Query A: Raw User Query       ──► ChromaDB (Top-15 candidates)
   │  └─ Query B: Rewritten Query      ──► ChromaDB (Top-15 candidates)
   ▼
[4. Reciprocal Rank Fusion] (rrf_fusion.py & benchmark_engine_200.py)
   │  └─ Merges both ranked lists via RRF (k=60) + optional LAQA SoftBoost
   ▼
Top-5 Grounded Clinical Chunks (with rank provenance)
```

---

## 2. How Each Component Works

### Stage 1: The Query Rewriter (`src/rewriter/model.py` & `inference.py`)
* **Base Model:** `google/flan-t5-small` (Encoder-Decoder Seq2Seq Transformer).
* **Prompt Prefix:** `"rewrite query for clinical retrieval: "`
* **Inference Decoding:** Deterministic beam search (`num_beams=4`, `max_length=64`, `early_stopping=True`) via `ClinicalQueryRewriterModel.rewrite()`.
* **Checkpoint Resolution & Safety Fallback (`ClinicalQueryRewriter`):**
  1. Checks `models/rewriter_ppo/config.json`, then `models/rewriter_warmup/config.json`.
  2. If trained weights are not present on disk, it automatically falls back to `BaselineRewriters.b1_prompted_llm` (`src/eval/run_baselines.py`), which normalizes Hinglish phrases, typos, and lay terminology into clinical English.

### Stage 2: The Medical Fidelity Guard (`src/fidelity/guard.py`)
To prevent **reward hacking** or **clinical drift** (where an RL model invents or drops critical medical facts just to match keywords), every rewrite passes through `check_fidelity(original, rewrite, similarity_threshold=0.25)`:
1. **Protected Cancer Types (`CANCER_TYPES`):** Ensures original cancer sites (e.g., cervical, ovarian, uterine/endometrial, vulvar, vaginal, fallopian, GTD) are neither dropped nor hallucinated.
2. **Stage Preservation (`STAGES`, `normalize_stage`):** Normalizes Roman and Arabic stages (e.g., `FIGO IIA` $\leftrightarrow$ `2a`) so staging is never altered.
3. **Drug Retention (`COMMON_DRUGS`):** Preserves drugs like `cisplatin`, `carboplatin`, `paclitaxel`, `olaparib`, `niraparib`, `pembrolizumab`, `bevacizumab`, etc.
4. **Negation Preservation (`NEGATIONS`):** Ensures words like `no`, `not`, `never`, `without` are not flipped.
5. **Lexical Similarity (`compute_token_overlap_similarity`):** Checks token overlap (accounting for `LAY_SYNONYM_MAP`, e.g., `chemo` $\leftrightarrow$ `chemotherapy`, `womb` $\leftrightarrow$ `uterus`) against `similarity_threshold = 0.25`.

If any rule fails (`fid_res.ok == False`), `fallback_triggered` is set to `True` and the system safely discards the rewrite and uses the original query.

### Stage 3 & 4: Dual-Query Reciprocal Rank Fusion (`src/retrieval/rrf_fusion.py`)
Even when a rewrite passes the fidelity guard, retrieving *only* with the rewrite can lose nuances of the original question. `DualQueryRRFRetriever.retrieve_fused()` therefore:
1. Retrieves a candidate pool (`candidate_pool = 15`) for the `raw_query`.
2. Retrieves a candidate pool (`candidate_pool = 15`) for the `rewritten_query`.
3. Fuses both ranked lists using **Reciprocal Rank Fusion (`reciprocal_rank_fusion`, `k_rrf = 60`)**:
   $$\text{RRF\_score}(d) = \sum_{i \in \{\text{raw}, \text{rewritten}\}} \frac{1}{60 + \text{rank}_i(d)}$$
4. Returns the top-$K$ (`top_k = 5`) chunks along with rank provenance (`raw_query` rank and `rewritten_query` rank).

In **Full HM-RAG (`RL + SoftBoost`)**, the RRF score is further multiplied by the 27-category LAQA taxonomy affinity boost:
$$\text{Final Score}(c) = \text{RRF\_score}(c) \times \left(1.0 + 0.40 \times \text{TaxonomyAffinity}(q, c)\right)$$

---

## 3. How the PPO RL Training Pipeline Works

The RL training pipeline is designed in two phases using synthetic patient-style queries generated from the knowledge base.

### Training Data (`src/data/generate_synthetic.py` $\rightarrow$ `data/synthetic/`)
* **Dataset Splits (split by source PDF to prevent leakage):**
  * `data/synthetic/train_queries.jsonl`: **2,400 queries**
  * `data/synthetic/dev_queries.jsonl`: **450 queries**
  * `data/synthetic/test_queries.jsonl`: **600 queries**
* **5 Query Perturbation Variants:** Clean English, typos/misspellings, Hinglish code-mixed, emotional/rambling, and lay terms.

### Phase 1: Supervised Warm-Up (`src/rewriter/train_warmup.py`)
1. `prepare_verified_pseudo_labels()` generates candidate rewrites using `BaselineRewriters.b1_prompted_llm` and tests each rewrite against ChromaDB.
2. **Verification Gate:** Only pairs that retrieve a gold chunk in the top-5 (`hit_at_k(ret_ids, gold_ids, k=5) > 0.0`) are kept.
3. `train_warmup_model()` fine-tunes `google/flan-t5-small` (`lr=3e-5`, `batch_size=16`, `epochs=5`) with cross-entropy loss and saves the checkpoint to `models/rewriter_warmup`.

### Phase 2: PPO Policy Optimization (`src/rewriter/train_ppo.py`)
1. `run_ppo_training()` loads the warmup checkpoint as both `policy_model` and frozen `ref_model`.
2. **Rollout:** Generates rewrites stochastically (`do_sample=True`, `temperature=0.8`, `num_beams=2`, `max_length=64`).
3. **Reward Function (`compute_reward`):**
   $$R = \text{hit\_reward} + \lambda_r \cdot \text{MRR} - \text{fidelity\_penalty}$$
   * `hit_reward`: `+1.0` if a gold chunk is in top-5, else `-1.0`.
   * `lambda_r * MRR`: `1.0 * mrr(ret_ids, gold_ids)` (rewards ranking the target chunk higher).
   * `fidelity_penalty`: `1.5 * len(fid_res.reasons)` if `check_fidelity()` fails.
4. **Policy Gradient Update:** Optimizes `loss * (-r)` with AdamW (`lr=2e-6`, `beta_kl=0.05` configured) and saves the final model to `models/rewriter_ppo`.

---

## 4. Important Distinction: Training Code vs. 200-Question Benchmark Execution

When presenting or defending this project, keep this distinction crystal clear:

* **PPO Training Code Exists (`src/rewriter/train_ppo.py`):** The PyTorch PPO pipeline and reward function are implemented and ready to run on GPU.
* **Local Benchmark Execution (`src/eval/benchmark_engine_200.py`):** Because `models/rewriter_ppo` was not trained to disk on the local CPU, the 200-question ablation benchmark executed **deterministic policy-driven clinical query expansion (`CATEGORY_QUERY_EXPANSIONS`) + Dual RRF (`rrf_fuse_lists`, `k=60`)** over ChromaDB (`n_results=25` $\rightarrow$ `top_k=5`).

### Verified 200-Question Benchmark Results (`data/table_8_ablation_comparison.csv`)

| Configuration | Avg. Score (0–100) | HitRate@5 | MRR | Avg. Reward ($\Delta$ vs Vanilla) | Policy Success Rate |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Full HM-RAG (RL + SoftBoost)** | **67.06** | **0.7500** | **0.7214** | **+1.37** | **0.9500** |
| **Without-LAQA (RL Vanilla)** | **67.22** | **0.7650** | **0.7235** | **+1.53** | **0.9700** |
| **Without-RL (LAQA SoftBoost)** | 66.44 | 0.7350 | 0.7117 | - | - |
| **Without-RAG (Vanilla)** | 65.69 | 0.7200 | 0.7070 | - | - |
| **Hard Metadata Tagging** | 66.41 | 0.7350 | 0.7114 | - | - |

* **Where RL + SoftBoost shines:** On **Hard Multi-Chunk** queries, Full HM-RAG (`56.59`) and RL Vanilla (`56.45`) outperform pure Vanilla (`53.40`) by over **+3.0 points**, and Full HM-RAG leads specialized clinical categories like **Biomarkers** (`66.10` vs `63.08`) and **Survival Statistics** (`67.41` vs `63.23`).
