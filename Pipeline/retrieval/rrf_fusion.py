"""
Reciprocal Rank Fusion (RRF) & Dual-Query Clinical Retriever
Performs dual retrieval with raw patient question and RL rewritten query,
applying RRF fusion and medical fidelity fallback.
"""

import time
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Any, Optional, Tuple

from Pipeline.rewriting.guard import check_fidelity, FidelityResult
from Pipeline.retrieval.retriever import ClinicalRetriever, RetrievedChunk, RetrievalResponse


def reciprocal_rank_fusion(
    ranked_lists: List[List[RetrievedChunk]],
    k_rrf: int = 60
) -> List[Tuple[RetrievedChunk, float, Dict[str, int]]]:
    """
    Standard Reciprocal Rank Fusion (RRF):
    RRF_score(d) = sum_{list i} (1.0 / (k_rrf + rank_i(d)))
    Returns list of (RetrievedChunk, fused_score, rank_provenance) sorted descending by score.
    """
    doc_scores: Dict[str, float] = {}
    doc_objects: Dict[str, RetrievedChunk] = {}
    doc_ranks: Dict[str, Dict[str, int]] = {}

    list_names = ["raw_query", "rewritten_query"] if len(ranked_lists) >= 2 else [f"list_{i}" for i in range(len(ranked_lists))]

    for list_idx, chunk_list in enumerate(ranked_lists):
        source_name = list_names[list_idx] if list_idx < len(list_names) else f"list_{list_idx}"
        for rank, chunk in enumerate(chunk_list, start=1):
            cid = chunk.chunk_id
            score_contrib = 1.0 / (k_rrf + rank)
            doc_scores[cid] = doc_scores.get(cid, 0.0) + score_contrib
            if cid not in doc_objects:
                doc_objects[cid] = chunk
            if cid not in doc_ranks:
                doc_ranks[cid] = {}
            doc_ranks[cid][source_name] = rank

    # Sort items by fused score
    sorted_cids = sorted(doc_scores.keys(), key=lambda cid: doc_scores[cid], reverse=True)

    results = []
    for cid in sorted_cids:
        results.append((doc_objects[cid], doc_scores[cid], doc_ranks[cid]))

    return results


@dataclass
class RRFRetrievalResponse:
    original_query: str
    rewritten_query: Optional[str]
    fidelity_result: FidelityResult
    fallback_used: bool
    fallback_reason: Optional[str]
    total_retrieved: int
    chunks: List[RetrievedChunk]
    rrf_scores: Dict[str, float]
    provenance: Dict[str, Dict[str, int]]
    latency_ms: float

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        d["chunks"] = [c.to_dict() for c in self.chunks]
        d["fidelity_result"] = self.fidelity_result.to_dict()
        return d


class DualQueryRRFRetriever:
    """
    Dual-Query retriever implementing RRR (Rewrite-Retrieve-Read) RRF ranking.
    Connects to ClinicalRetriever for ChromaDB execution.
    """

    def __init__(self, base_retriever: Optional[ClinicalRetriever] = None, k_rrf: int = 60):
        self.base_retriever = base_retriever
        self.k_rrf = k_rrf

    def _get_base_retriever(self) -> ClinicalRetriever:
        if self.base_retriever is None:
            self.base_retriever = ClinicalRetriever()
        return self.base_retriever

    def _retrieve_single(self, query_text: str, pool_size: int) -> List[RetrievedChunk]:
        retriever = self._get_base_retriever()
        if hasattr(retriever, "retrieve_by_text"):
            resp = retriever.retrieve_by_text(query_text, top_k=pool_size)
        else:
            resp = retriever.retrieve(query_text, top_k=pool_size)
        return resp.chunks

    def retrieve_fused(
        self,
        raw_query: str,
        rewritten_query: Optional[str] = None,
        top_k: int = 5,
        candidate_pool: int = 15
    ) -> RRFRetrievalResponse:
        t_start = time.perf_counter()

        # 1. Fidelity Guard Check
        fidelity_res = FidelityResult(ok=True)
        fallback_used = False
        fallback_reason = None

        if rewritten_query and rewritten_query.strip():
            fidelity_res = check_fidelity(raw_query, rewritten_query)
            if not fidelity_res.ok:
                fallback_used = True
                fallback_reason = f"Fidelity guard failure: {'; '.join(fidelity_res.reasons)}"
        else:
            fallback_used = True
            fallback_reason = "No rewritten query provided."

        # 2. Retrieve Raw Query Candidates
        raw_chunks = self._retrieve_single(raw_query, candidate_pool)

        if fallback_used or not rewritten_query:
            # Fall back to raw query results only
            final_chunks = raw_chunks[:top_k]
            rrf_scores = {c.chunk_id: round(1.0 / (self.k_rrf + idx), 5) for idx, c in enumerate(final_chunks, start=1)}
            provenance = {c.chunk_id: {"raw_query": idx} for idx, c in enumerate(final_chunks, start=1)}

            latency = (time.perf_counter() - t_start) * 1000
            return RRFRetrievalResponse(
                original_query=raw_query,
                rewritten_query=rewritten_query,
                fidelity_result=fidelity_res,
                fallback_used=True,
                fallback_reason=fallback_reason,
                total_retrieved=len(final_chunks),
                chunks=final_chunks,
                rrf_scores=rrf_scores,
                provenance=provenance,
                latency_ms=round(latency, 2)
            )

        # 3. Retrieve Rewritten Query Candidates
        rew_chunks = self._retrieve_single(rewritten_query, candidate_pool)

        # 4. Reciprocal Rank Fusion
        fused = reciprocal_rank_fusion([raw_chunks, rew_chunks], k_rrf=self.k_rrf)
        top_fused = fused[:top_k]

        final_chunks = [item[0] for item in top_fused]
        rrf_scores = {item[0].chunk_id: round(item[1], 5) for item in top_fused}
        provenance = {item[0].chunk_id: item[2] for item in top_fused}

        latency = (time.perf_counter() - t_start) * 1000
        return RRFRetrievalResponse(
            original_query=raw_query,
            rewritten_query=rewritten_query,
            fidelity_result=fidelity_res,
            fallback_used=False,
            fallback_reason=None,
            total_retrieved=len(final_chunks),
            chunks=final_chunks,
            rrf_scores=rrf_scores,
            provenance=provenance,
            latency_ms=round(latency, 2)
        )
