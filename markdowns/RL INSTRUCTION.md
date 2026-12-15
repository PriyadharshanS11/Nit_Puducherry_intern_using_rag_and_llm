# Build Brief: RL Query Rewriter ("LAQA") for a Cancer-Information RAG System

Audience: a coding agent (e.g., Antigravity) working in this repo. Read the whole brief before writing code.
Ask the human before deciding anything listed under "Open decisions".

## 1. Goal (one paragraph)

Build a **pre-retrieval query rewriter** trained with reinforcement learning, in the style of the
Rewrite-Retrieve-Read (RRR) paper (Ma et al., EMNLP 2023, arXiv:2305.14283). The rewriter takes a raw
patient-style question (possibly misspelled, emotional, or Hindi-English code-mixed) and produces a clean
English search query. The retriever (Chroma) and the reader LLM stay **frozen**. Only the rewriter is trained.
The research question is: *does an RL-trained rewriter improve chunk retrieval for messy and code-mixed
cancer queries compared with embedding the raw query?*

## 2. Scope

In scope: knowledge-base ingestion, evaluation harness, baselines, synthetic query dataset, rewriter
warm-up (supervised), PPO training, inference wrapper with safety fallbacks.

Out of scope for now (do not build): empathy/sentiment layer, fact-checker, chat UI, reranking, any change
to the retriever's embedding model during training.

## 3. System overview

```
raw query -> [rewriter (trainable, small seq2seq)] -> rewritten query
raw query + rewritten query -> Chroma retrieval -> fused top-k chunks -> frozen reader LLM -> answer
```

Rules:
- Retrieve with BOTH the original and the rewritten query and fuse the rankings (Reciprocal Rank Fusion).
  Never retrieve with the rewrite alone in the final system. The rewrite can drift from the user's meaning.
- The reader/generator must receive the ORIGINAL user query, not only the rewrite.
- If the fidelity check (section 8) fails, fall back to the original query only.

## 4. Knowledge base

- Source: NCI PDQ **patient-version** cancer information summaries (English, lay language), obtained from
  the NCBI Bookshelf / cancer.gov pages. Reuse policy: https://www.cancer.gov/policies/copyright-reuse
  - Text only; no graphics.
  - Credit the National Cancer Institute as the source.
  - Do not use NCI/PDQ logos or present processed output as "PDQ" branded content.
  - Respect each site's terms and robots.txt; throttle requests; cache downloads locally.
- Chunking: split by section heading first, then by size (target about 300-500 tokens, small overlap).
  Keep chunking deterministic and versioned.
- Metadata per chunk: `chunk_id`, `doc_id`, `title`, `cancer_type`, `section`, `url`, `fetched_at`.
- Store in Chroma. Embedding model is configurable (see Open decisions); default to a multilingual
  embedding model so original code-mixed queries can still be embedded.

## 5. Baselines and evaluation (build this BEFORE any training)

Implement a single evaluation script producing a table, runnable on any query set.

Variants:
1. B0: raw query -> retrieve
2. B1: prompted LLM rewriter (few-shot, frozen) -> retrieve
3. B2: B1 fused with original query (RRF)
4. B3: pretrained small rewriters from Hugging Face (see section 12), zero-shot
5. R1: warm-up-only rewriter (after phase 3)
6. R2: PPO-trained rewriter (after phase 4)
7. R2 + fusion with the original query (final system)

Metrics: Hit@k, Recall@k (k = 1, 3, 5, 10), MRR, nDCG@10. Report per query type (clean English, misspelled,
code-mixed, emotional) and overall, with bootstrap confidence intervals.
Also log a **drift rate**: fraction of rewrites that drop or change a protected entity (section 8).

## 6. Synthetic query dataset

No real patient data. Generate queries from chunks with an LLM, keeping the source `chunk_id` as the gold label.

- For each sampled chunk, generate patient-style questions answerable from that chunk.
- For each question, produce variants: (a) clean English, (b) typos/misspellings, (c) Hinglish / Romanized Hindi
  code-mixed, (d) emotional or rambling phrasing, (e) lay terms instead of medical terms.
- Gold = the source chunk (and optionally other chunks the human marks relevant in a small annotated sample).
- **Split by source document, not by query**, so train/dev/test chunks never overlap. Prevent leakage.
- Human review: write a script that exports a random sample (at least 100 queries) to CSV for manual
  checking of query quality and gold labels. Report the estimated label-error rate.
- Store the dataset as versioned JSONL: `query_id, text, variant_type, language_mix, gold_chunk_ids, split`.

## 7. Training the rewriter (follows RRR, section 3.2 and appendix B of the paper)

Base model: a small encoder-decoder (T5 family; see Open decisions). Use Hugging Face Transformers.

Phase 3: supervised warm-up
- Build pseudo labels by prompting an LLM to rewrite each training query.
- Keep only pairs where the rewrite retrieves a gold chunk in the top-k (this mirrors the paper, which keeps
  rewrites that led to a correct reader answer).
- Fine-tune with standard cross-entropy. Paper reference values: lr 3e-5, batch 16-20, 6-12 epochs.

Phase 4: PPO
- MDP: state = input query plus tokens generated so far; action = next token; episode ends at EOS; reward
  is computed once on the finished rewrite by running retrieval.
- Algorithm: PPO with GAE and a value head initialized from the policy. Use Hugging Face TRL.
  **Pin a specific TRL version** (its PPO API has changed across releases) and follow that version's docs.
- Reward (start here, make configurable):
  `R = hit(+1 if gold chunk in top-k else -1) + lambda_r * reciprocal_rank
       - beta * KL(policy || warmup_policy) - lambda_f * fidelity_penalty`
  Paper reference values (their setting, tune for ours): PPO lr 2e-6, KL target 0.2, adaptive beta with
  initial 0.001 and K_beta 0.1, 4-beam search at inference.
- Reward hacking guards: log sample rewrites every N steps; monitor rewrite length, KL, and drift rate; stop
  if rewrites degenerate (keyword stuffing, copying the gold chunk text, empty outputs).
- Compute: assume a single GPU or Colab. Keep the base model small, support LoRA/quantization, and make
  batch sizes configurable.

## 8. Fidelity guard (important: rewrites must not change the medical meaning)

Implement `check_fidelity(original, rewrite) -> (ok: bool, reasons: list)`:
- Protected entities from the original must appear in the rewrite (after normalization/transliteration):
  cancer type, drug/treatment names, numbers and doses, negations ("no", "not"), time expressions.
- Embedding similarity between original and rewrite must exceed a configurable threshold.
- The rewrite must not introduce new diagnoses, drugs, or symptoms absent from the original, except via the
  allowed mapping from lay terms to standard medical terms.
- On failure: use the original query only, and log the reason.
The same function supplies the penalty term in the PPO reward and the drift-rate metric in evaluation.

## 9. Repository layout (suggested)

```
configs/            # yaml: data, model, ppo, eval
data/               # raw, processed, synthetic (gitignored except small samples)
src/kb/             # download, parse, chunk, index into Chroma
src/data/           # synthetic query generation, splits, review export
src/retrieval/      # retriever wrapper, RRF fusion
src/rewriter/       # model, warmup training, PPO training, inference
src/fidelity/       # entity extraction, similarity checks
src/eval/           # metrics, baselines, report tables
scripts/            # entry points
tests/              # unit tests
```

## 10. Acceptance criteria

- One command builds the Chroma index from the cached PDQ text; reruns are deterministic.
- One command runs all baselines and prints/saves the metrics table with confidence intervals.
- Unit tests for chunking, RRF fusion, metric functions, fidelity checks, and split-leakage detection.
- Warm-up and PPO runs are reproducible from a config file and a seed; logs include rewards, KL, rewrite
  samples, and drift rate.
- A short README explains setup, commands, and known limitations.

## 11. Rules for the agent

- Do not fabricate datasets, results, citations, or metrics. Report only what the code actually computes.
- Do not claim clinical validity. This is a research prototype; outputs are not medical advice.
- Keep secrets (API keys) in environment variables, never in the repo.
- Prefer small, verifiable steps: finish and test each phase before starting the next.
- If a requirement is ambiguous or conflicts with another, stop and ask the human.

## 12. Existing Hugging Face models found (candidates for baselines or initialization; quality unverified)

These were located by search and were not benchmarked for this task. Evaluate them as baseline B3 before
deciding whether to initialize from them.
- `catyung/t5l-turbo-hotpot-0331`: a T5-large rewriter whose model card cites the RRR paper; trained for
  HotpotQA-style web-search queries in English, so it likely transfers poorly to cancer or code-mixed queries.
- `prhegde/t5-query-reformulation-RL`: T5-base, supervised on MS-MARCO query pairs then fine-tuned with a
  policy-gradient method using a paraphrase-diversity reward (code: github.com/PraveenSH/RL-Query-Reformulation).
  Useful as a reference implementation of RL-trained rewriting; its reward is not designed for retrieval hits.
- `HugSena13/neuroRewriter`: flan-t5-small fine-tuned to turn medical questions into keyword queries
  (neurology/neurosurgery only). Its own model card warns that rewrites can slightly alter medical intent,
  which is exactly the risk the fidelity guard addresses.
- Dataset `karanverma19/CodeMix_Query_Normalization_India`: only about 100 Hinglish/Punjabi samples. Too
  small for training; usable as a tiny sanity-check set.
No public cancer-specific, code-mixed, RL-trained rewriter was found, which is the gap this project targets.

## 13. Open decisions (ask the human)

1. Rewriter base model: `flan-t5-base`, `t5-base`, or a larger/smaller option, given available GPU memory.
2. Embedding model for Chroma (multilingual vs English-only).
3. Frozen reader LLM and API budget (used for pseudo-labels, synthetic queries, and the final reader).
4. Which languages and code-mix types are in scope (Hinglish only, or also Tamil/others).
5. Whether to keep a prompted-LLM rewriter as the main system if PPO gains are small.