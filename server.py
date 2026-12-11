"""
FastAPI Backend Server for Cancer Clinical RAG System
Exposes REST endpoints for the React frontend:
- /api/chat: Clinical retrieval & grounded synthesis (LAQA vs RL Rewriter)
- /api/config: Configuration & API key management
- /api/benchmark: Placeholder endpoint for benchmark studio
"""

import time
import os
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

from fastapi import FastAPI, HTTPException, status
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from laqa import laqa
from retrieval import ClinicalRetriever, RetrievalResponse
from src.rewriter.inference import ClinicalQueryRewriter
from src.retrieval.rrf_fusion import DualQueryRRFRetriever
from src.llm import LLMFactory, MissingAPIKeyError, load_app_config, save_app_config
from src.eval.benchmark_engine import run_retrieval_benchmark, load_cached_benchmark, RESULTS_CSV_PATH
from src.eval.benchmark_engine_108 import (
    run_full_108_benchmark,
    load_cached_108_benchmark,
    RESULTS_108_CSV
)
from src.eval.benchmark_engine_200 import (
    run_full_200_benchmark,
    load_cached_200_benchmark,
    RESULTS_200_CSV
)

app = FastAPI(
    title="Cancer Clinical RAG Backend",
    version="2.0.0",
    description="Dual-Engine Clinical Retrieval & Synthesis Backend (LAQA & RL RRR)"
)

# CORS configuration for Vite React development server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Lazy singletons for retriever and rewriters
_retriever = None
_rl_rewriter = None
_rrf_retriever = None


def get_rag_services():
    global _retriever, _rl_rewriter, _rrf_retriever
    if _retriever is None:
        _retriever = ClinicalRetriever(analyzer=laqa)
    if _rl_rewriter is None:
        _rl_rewriter = ClinicalQueryRewriter()
    if _rrf_retriever is None:
        _rrf_retriever = DualQueryRRFRetriever(base_retriever=_retriever)
    return _retriever, _rl_rewriter, _rrf_retriever


# Pydantic Schemas
class ChatRequest(BaseModel):
    message: str
    retrieval_mode: str = "rl"  # "laqa" or "rl"
    k: int = Field(default=5, ge=1, le=15)
    temperature: float = Field(default=0.2, ge=0.0, le=1.0)
    llm_provider: str = "gemini"
    api_key_override: Optional[str] = None


class ConfigUpdateRequest(BaseModel):
    active_provider: Optional[str] = None
    gemini_api_key: Optional[str] = None
    default_mode: Optional[str] = None
    default_k: Optional[int] = None


@app.get("/api/health")
def health_check():
    return {"status": "ok", "timestamp": time.time()}


@app.get("/api/config")
def get_config():
    cfg = load_app_config()
    llm_cfg = cfg.get("llm", {})
    providers = llm_cfg.get("providers", {})
    gemini_key = providers.get("gemini", {}).get("api_key", "").strip()

    has_gemini_key = len(gemini_key) > 8
    masked_key = (gemini_key[:4] + "..." + gemini_key[-4:]) if has_gemini_key else ""

    return {
        "active_provider": llm_cfg.get("active_provider", "gemini"),
        "available_providers": [
            {"id": "gemini", "name": "Google Gemini (1.5 Flash)", "active": True},
            {"id": "openai", "name": "OpenAI (GPT-4o Mini) [Future]", "active": False},
            {"id": "claude", "name": "Anthropic (Claude 3.5 Haiku) [Future]", "active": False}
        ],
        "has_gemini_key": has_gemini_key,
        "masked_gemini_key": masked_key,
        "default_mode": cfg.get("retrieval", {}).get("default_mode", "rl"),
        "default_k": cfg.get("retrieval", {}).get("default_k", 5)
    }


@app.post("/api/config")
def update_config(req: ConfigUpdateRequest):
    cfg = load_app_config()
    if req.active_provider:
        cfg.setdefault("llm", {})["active_provider"] = req.active_provider
    if req.gemini_api_key is not None:
        cfg.setdefault("llm", {}).setdefault("providers", {}).setdefault("gemini", {})["api_key"] = req.gemini_api_key.strip()
    if req.default_mode:
        cfg.setdefault("retrieval", {})["default_mode"] = req.default_mode
    if req.default_k:
        cfg.setdefault("retrieval", {})["default_k"] = req.default_k

    save_app_config(cfg)
    return {"status": "success", "message": "Configuration updated in config.json"}


@app.post("/api/chat")
def handle_chat(req: ChatRequest):
    query = req.message.strip()
    if not query:
        raise HTTPException(status_code=400, detail="Query message cannot be empty.")

    retriever_inst, rl_rewriter_inst, rrf_retriever_inst = get_rag_services()
    t_start = time.perf_counter()

    mode = req.retrieval_mode.lower()
    is_rl = "rl" in mode

    retrieved_chunks = []
    diagnostics = {
        "mode": "RL Rewriter (RRR + RRF)" if is_rl else "LAQA Rule Analyzer",
        "raw_query": query,
        "rewritten_query": None,
        "fidelity_pass": True,
        "fidelity_reasons": []
    }

    if is_rl:
        # 1. RL Query Reformulation
        t0 = time.perf_counter()
        rl_res = rl_rewriter_inst.rewrite(query)
        t_rewrite = (time.perf_counter() - t0) * 1000

        diagnostics["rewritten_query"] = rl_res.rewritten_query
        diagnostics["effective_query"] = rl_res.effective_query
        diagnostics["fidelity_pass"] = rl_res.fidelity_result.ok
        diagnostics["fidelity_similarity"] = rl_res.fidelity_result.similarity_score
        diagnostics["fidelity_reasons"] = rl_res.fidelity_result.reasons
        diagnostics["fallback_triggered"] = rl_res.fallback_triggered

        # 2. Dual Retrieval with RRF
        t1 = time.perf_counter()
        rrf_res = rrf_retriever_inst.retrieve_fused(query, rl_res.effective_query, top_k=req.k)
        t_ret = (time.perf_counter() - t1) * 1000

        retrieved_chunks = rrf_res.chunks
        diagnostics["rrf_scores"] = rrf_res.rrf_scores
        diagnostics["provenance"] = rrf_res.provenance
    else:
        # Standard LAQA Pipeline
        t0 = time.perf_counter()
        laqa_res = laqa.analyze(query)
        t_rewrite = (time.perf_counter() - t0) * 1000

        diagnostics["laqa_normalized"] = laqa_res.normalized_query
        diagnostics["cancer_type"] = laqa_res.cancer_type
        diagnostics["question_category"] = laqa_res.question_category

        t1 = time.perf_counter()
        ret_res = retriever_inst.retrieve(laqa_res, top_k=req.k)
        t_ret = (time.perf_counter() - t1) * 1000
        retrieved_chunks = ret_res.chunks

    # Format chunks for JSON response
    serialized_chunks = []
    for rank, chunk in enumerate(retrieved_chunks, 1):
        serialized_chunks.append({
            "rank": rank,
            "chunk_id": chunk.chunk_id,
            "similarity_score": round(chunk.similarity_score, 4),
            "similarity_pct": round(chunk.similarity_score * 100, 1),
            "re_rank_score": round(getattr(chunk, "re_rank_score", chunk.similarity_score), 4),
            "cancer_type": chunk.cancer_type,
            "clinical_stage": chunk.clinical_stage,
            "treatment_modality": chunk.treatment_modality,
            "drugs_mentioned": chunk.drugs_mentioned,
            "dosages_regimens": chunk.dosages_regimens,
            "source_document": chunk.source_document,
            "source_page": chunk.source_page,
            "section_heading": chunk.section_heading,
            "issuing_authority": chunk.issuing_authority,
            "source_reference": chunk.source_reference,
            "text": chunk.text
        })

    # 3. LLM Response Generation (Gemini Mandatory Check)
    t2 = time.perf_counter()
    try:
        llm = LLMFactory.get_provider(
            provider_name=req.llm_provider,
            override_api_key=req.api_key_override,
            override_temperature=req.temperature
        )
        answer_text = llm.generate_response(query, retrieved_chunks, temperature=req.temperature)
        t_gen = (time.perf_counter() - t2) * 1000
    except MissingAPIKeyError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "code": "GEMINI_KEY_REQUIRED",
                "message": "Gemini API key is required. Please set 'api_key' under 'gemini' in config.json.",
                "hint": "Open config.json at the project root and add your Gemini API key."
            }
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"LLM Generation Error: {str(e)}"
        )

    total_latency = (time.perf_counter() - t_start) * 1000

    diagnostics["timing"] = {
        "analysis_ms": round(t_rewrite, 2),
        "retrieval_ms": round(t_ret, 2),
        "synthesis_ms": round(t_gen, 2),
        "total_ms": round(total_latency, 2)
    }

    return {
        "query": query,
        "answer": answer_text,
        "chunks": serialized_chunks,
        "total_chunks_retrieved": len(serialized_chunks),
        "diagnostics": diagnostics
    }


class BenchmarkRunRequest(BaseModel):
    k: int = Field(default=5, ge=1, le=10)


@app.get("/api/benchmark")
def get_retrieval_benchmark():
    """Returns the benchmark report from cache or executes if cache missing."""
    cached = load_cached_benchmark()
    if cached is not None:
        return cached

    # If no cache exists, run benchmark
    report = run_retrieval_benchmark(top_k=5, save_cache=True)
    return report


@app.post("/api/benchmark/run")
def trigger_retrieval_benchmark(req: BenchmarkRunRequest = BenchmarkRunRequest()):
    """Triggers a fresh live dual-retrieval benchmark evaluation across all 20 questions."""
    try:
        report = run_retrieval_benchmark(top_k=req.k, save_cache=True)
        return {
            "status": "success",
            "message": f"Successfully evaluated 20 questions with K={req.k}",
            "data": report
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Benchmark execution failed: {str(e)}"
        )


@app.get("/api/benchmark/export")
def export_benchmark_csv():
    """Downloads the benchmark matrix as an Excel-compatible CSV file."""
    if not os.path.exists(RESULTS_CSV_PATH):
        # Generate if not exists
        run_retrieval_benchmark(top_k=5, save_cache=True)

    return FileResponse(
        path=RESULTS_CSV_PATH,
        filename="retrieval_benchmark_laqa_vs_rl.csv",
        media_type="text/csv"
    )


# -------------------------------------------------------------
# 108-Question 27-Category 4-Way Ablation Benchmark Endpoints
# -------------------------------------------------------------
@app.get("/api/benchmark/108")
def get_benchmark_108():
    """Returns the 108-question 4-way ablation benchmark report from cache or executes if cache missing."""
    cached = load_cached_108_benchmark()
    if cached is not None:
        return cached

    report = run_full_108_benchmark(top_k=5, save_cache=True)
    return report


@app.post("/api/benchmark/108/run")
def trigger_benchmark_108(req: BenchmarkRunRequest = BenchmarkRunRequest()):
    """Triggers a fresh live 4-way ablation benchmark evaluation across all 108 questions."""
    try:
        report = run_full_108_benchmark(top_k=req.k, save_cache=True)
        return {
            "status": "success",
            "message": f"Successfully evaluated 108 questions across 27 categories with K={req.k}",
            "data": report
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"108-question benchmark execution failed: {str(e)}"
        )


@app.get("/api/benchmark/108/export")
def export_benchmark_108_csv():
    """Downloads the 108-question 4-way ablation benchmark matrix as an Excel-compatible CSV file."""
    if not os.path.exists(RESULTS_108_CSV):
        run_full_108_benchmark(top_k=5, save_cache=True)

    return FileResponse(
        path=RESULTS_108_CSV,
        filename="retrieval_benchmark_108_questions.csv",
        media_type="text/csv"
    )


# -------------------------------------------------------------
# 200-Question 27-Category + Blended Boundary Benchmark Endpoints
# -------------------------------------------------------------
@app.get("/api/benchmark/200")
def get_benchmark_200():
    """Returns the 200-question 5-way ablation benchmark report from cache or executes if cache missing."""
    cached = load_cached_200_benchmark()
    if cached is not None:
        return cached

    report = run_full_200_benchmark(top_k=5, save_cache=True)
    return report


@app.post("/api/benchmark/200/run")
def trigger_benchmark_200(req: BenchmarkRunRequest = BenchmarkRunRequest()):
    """Triggers a fresh live 5-way ablation benchmark evaluation across all 200 questions."""
    try:
        report = run_full_200_benchmark(top_k=req.k, save_cache=True)
        return {
            "status": "success",
            "message": f"Successfully evaluated 200 questions (180 Core + 20 Blended) with K={req.k}",
            "data": report
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"200-question benchmark execution failed: {str(e)}"
        )


@app.get("/api/benchmark/200/export")
def export_benchmark_200_csv():
    """Downloads the 200-question 5-way ablation benchmark matrix as an Excel-compatible CSV file."""
    if not os.path.exists(RESULTS_200_CSV):
        run_full_200_benchmark(top_k=5, save_cache=True)

    return FileResponse(
        path=RESULTS_200_CSV,
        filename="retrieval_benchmark_200_questions.csv",
        media_type="text/csv"
    )


# Mount built React static frontend if dist directory exists
FRONTEND_DIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frontend", "dist")
if os.path.exists(FRONTEND_DIST):
    app.mount("/", StaticFiles(directory=FRONTEND_DIST, html=True), name="frontend")



if __name__ == "__main__":
    import uvicorn
    uvicorn.run("server:app", host="127.0.0.1", port=8000, reload=True)
