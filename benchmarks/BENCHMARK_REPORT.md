# 200-Question Pipeline Diagnostic Report

## What Was Asked
- Diagnose the RL Vanilla pipeline (`Pipeline/rewriting/` → `Pipeline/retrieval/` → `Pipeline/Agent pipeline/`) across all 200 oncology benchmark questions using local Ollama (`llama3.2:3b`) outputs.
- Measure multi-depth retrieval (`Recall@5, @10, @20, @50` and `MRR`) for **Raw**, **Rewritten**, and **RL RRF**.
- Quantify **Retrieval Headroom (`Run B - Run A`)** and classify all 200 questions into mutually exclusive failure buckets.

## 1. Retrieval Depth Diagnosis (200Q, 95% Bootstrap CI)
| Mode | Recall@5 | Recall@10 | Recall@20 | Recall@50 | Hit@5 | Hit@50 | MRR |
|---|---:|---:|---:|---:|---:|---:|---:|
| Raw Query | 0.0050 | 0.0250 | 0.0525 | 0.0917 | 0.0050 | 0.1100 | 0.0092 |
| Rewritten Only | 0.0050 | 0.0250 | 0.0525 | 0.0917 | 0.0050 | 0.1100 | 0.0092 |
| RL Vanilla (RRF) | 0.0050 | 0.0250 | 0.0525 | 0.0917 | 0.0050 | 0.1100 | 0.0092 |

- **Fidelity Guard Fallback Rate:** 0/200 (0.0%)
- **Avg Rewrite Latency:** 0.96 ms/query

## 2. Headroom (Ollama `llama3.2:3b`, 1-Agent)
- **Run A (Current RL Vanilla Retrieval):** `0.8677` (95% CI: `[0.8317, 0.9003]`)
- **Run B (Gold Chunks Oracle):** `0.9528` (95% CI: `[0.9292, 0.9748]`)
- **Retrieval Headroom (B - A):** `+0.0851`

## 3. Per-Question Failure Buckets (200 Questions)
- **RETRIEVAL_FAIL**: 199 (99.5%)
- **PASS**: 1 (0.5%)

### Retrieval Fail Breakdown
- **recall_problem**: 178
- **ranking_problem**: 21

## 4. Breakdown by Complexity Tier & 11-Category Taxonomy
- **By Complexity Tier:** Every tier (`Easy Single-Chunk`: 54, `Easy Multi-Chunk`: 45, `Hard Single-Chunk`: 53 fail / 1 pass, `Hard Multi-Chunk`: 27, `Blended Boundary (EM)`: 20) is dominated by `RETRIEVAL_FAIL` on exact gold `chunk_id`.
- **By 11-Category Taxonomy:** `general` (47), `treatment` (26), `pathology` (21), `prognosis` (19), `biomarker` (14), `diagnosis` (14), `epidemiology` (13 fail / 1 pass), `investigation` (13), `side_effects` (13), `staging` (13), `mechanism` (6).

## 5. What Was Inferred from the Benchmark
1. **Exact-ID Recall vs. Clinical Entity Recall (Incomplete Gold Chunks):**
   - Exact gold `chunk_id` appears in top-5 only **1/200 (0.5%)** times and in top-50 only **22/200 (11.0%)** times (`178` recall problems, `21` ranking problems).
   - Yet **Run A** (`1_agent`, `llama3.2:3b`) still achieved **`0.8677` entity recall** because multiple chunks in the 11,039-chunk corpus cover overlapping clinical facts (confirming Roadmap Warning #1: single-ID gold labels undercount semantically equivalent retrieved chunks).
2. **Real Retrieval Headroom (`Run B - Run A = +0.0851`):**
   - Even accounting for equivalent chunks, giving `llama3.2:3b` the exact gold chunks (**Run B**: `0.9528`, 95% CI `[0.9292, 0.9748]`) beats current RL Vanilla retrieval (**Run A**: `0.8677`, 95% CI `[0.8317, 0.9003]`) with **non-overlapping 95% CIs**.
   - **Conclusion:** Candidate generation (`all-MiniLM-L6-v2` dense-only) is the #1 bottleneck to fix next (e.g., **hybrid BM25 + dense retrieval**, followed by a cross-encoder reranker for the 21 ranking misses).
3. **Rewriter Status on 200Q:**
   - `Raw`, `Rewritten`, and `RL Vanilla (RRF)` produced **identical** scores (`Recall@5=0.0050`, `MRR=0.0092`, `0` guard fallbacks) because no trained `models/rewriter_ppo` or `models/rewriter_warmup` weights are present on disk; the rule-based fallback leaves clean English queries unchanged.
4. **Next Action (Decision Rule):**
   - Spot-check 20 `RETRIEVAL_FAIL` questions to separate true misses from equivalent-chunk gold gaps, then test **hybrid BM25 + dense MiniLM** on the same 200Q diagnostic.
