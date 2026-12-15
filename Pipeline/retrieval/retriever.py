"""
RL Vanilla Clinical Retriever (ChromaDB Dense Cosine Search).
"""

import os
import time
import logging
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional, Any

import chromadb
from chromadb.utils import embedding_functions

logger = logging.getLogger("ClinicalRetriever")

DEFAULT_COLLECTION = "gynecological_cancer_rag"


def _find_default_chroma_path() -> str:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    pipeline_dir = os.path.abspath(os.path.join(base_dir, ".."))
    root_dir = os.path.abspath(os.path.join(pipeline_dir, ".."))
    candidates = [
        os.path.join(pipeline_dir, "embedding", "chroma_db"),
        os.path.join(root_dir, "03_ChromaDB_Vector_Database"),
        os.path.join(os.getcwd(), "Pipeline", "embedding", "chroma_db"),
    ]
    for c in candidates:
        if os.path.exists(c):
            return os.path.abspath(c)
    return os.path.abspath(candidates[0])


DEFAULT_DB_PATH = _find_default_chroma_path()


@dataclass
class RetrievedChunk:
    chunk_id: str
    text: str
    similarity_score: float
    cosine_distance: float
    re_rank_score: float
    entity_match_hits: List[str]
    cancer_type: str
    chunk_type: str
    clinical_stage: str
    treatment_modality: str
    drugs_mentioned: str
    dosages_regimens: str
    procedures: str
    source_document: str
    source_page: str
    section_heading: str
    issuing_authority: str
    source_reference: str
    raw_metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class RetrievalResponse:
    original_query: str
    normalized_query: str
    language: str
    cancer_type: Optional[str]
    question_category: str
    applied_filter: Dict[str, Any]
    fallback_used: bool
    fallback_reason: Optional[str]
    total_retrieved: int
    chunks: List[RetrievedChunk]
    latency_ms: float

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        d["chunks"] = [c.to_dict() for c in self.chunks]
        return d


class ClinicalRetriever:
    """Dense vector retriever backed by ChromaDB (all-MiniLM-L6-v2, cosine distance)."""

    def __init__(
        self,
        db_path: Optional[str] = None,
        collection_name: str = DEFAULT_COLLECTION,
    ):
        self.db_path = os.path.abspath(db_path) if db_path else DEFAULT_DB_PATH
        if not os.path.exists(self.db_path):
            raise FileNotFoundError(f"ChromaDB directory not found at: {self.db_path}")
        self.collection_name = collection_name

        self.client = chromadb.PersistentClient(path=self.db_path)
        self.embedding_fn = embedding_functions.DefaultEmbeddingFunction()
        self.collection = self.client.get_collection(
            name=self.collection_name,
            embedding_function=self.embedding_fn,
        )
        self.total_records = self.collection.count()
        logger.info("Connected to '%s' (%d records) at %s", self.collection_name, self.total_records, self.db_path)

    def retrieve_by_text(
        self,
        query_text: str,
        top_k: int = 5,
        distance_threshold: Optional[float] = None,
    ) -> RetrievalResponse:
        """Executes pure dense cosine similarity search for a plain query string."""
        start_time = time.perf_counter()
        text = (query_text or "").strip()
        if not text:
            return RetrievalResponse(
                original_query=query_text or "",
                normalized_query="",
                language="en",
                cancer_type=None,
                question_category="general",
                applied_filter={},
                fallback_used=False,
                fallback_reason="Empty query text.",
                total_retrieved=0,
                chunks=[],
                latency_ms=round((time.perf_counter() - start_time) * 1000, 2),
            )

        results = self.collection.query(
            query_texts=[text],
            n_results=max(top_k, 1),
            include=["documents", "metadatas", "distances"],
        )

        chunks: List[RetrievedChunk] = []
        ids = results.get("ids") or [[]]
        if ids and ids[0]:
            for i, cid in enumerate(ids[0]):
                doc_text = results["documents"][0][i]
                dist = float(results["distances"][0][i])
                if distance_threshold is not None and dist > distance_threshold:
                    continue
                meta = results["metadatas"][0][i] if results.get("metadatas") else {}
                sim_score = max(0.0, min(1.0, 1.0 - dist))
                doc_name = meta.get("source_document", "Unknown Document")
                raw_page = meta.get("source_page", "Unknown Page")
                page_info = raw_page if str(raw_page).lower().startswith("page") else f"Page {raw_page}"

                chunks.append(
                    RetrievedChunk(
                        chunk_id=cid,
                        text=doc_text,
                        similarity_score=round(sim_score, 4),
                        cosine_distance=round(dist, 4),
                        re_rank_score=round(sim_score, 4),
                        entity_match_hits=[],
                        cancer_type=meta.get("cancer_type", "Unknown"),
                        chunk_type=meta.get("chunk_type", "General"),
                        clinical_stage=meta.get("clinical_stage", "Not Specified"),
                        treatment_modality=meta.get("treatment_modality", "Not Specified"),
                        drugs_mentioned=meta.get("drugs_mentioned", "None"),
                        dosages_regimens=meta.get("dosages_regimens", "None"),
                        procedures=meta.get("procedures", "None"),
                        source_document=doc_name,
                        source_page=page_info,
                        section_heading=meta.get("section_heading", "General"),
                        issuing_authority=meta.get("issuing_authority", "Standard Guideline"),
                        source_reference=f"{doc_name} ({page_info})",
                        raw_metadata=meta,
                    )
                )

        elapsed_ms = round((time.perf_counter() - start_time) * 1000, 2)
        return RetrievalResponse(
            original_query=query_text,
            normalized_query=text,
            language="en",
            cancer_type=None,
            question_category="general",
            applied_filter={},
            fallback_used=False,
            fallback_reason=None,
            total_retrieved=len(chunks),
            chunks=chunks[:top_k],
            latency_ms=elapsed_ms,
        )

    def retrieve(
        self,
        query_input: str,
        top_k: int = 5,
        distance_threshold: Optional[float] = None,
    ) -> RetrievalResponse:
        """Alias for retrieve_by_text for backwards compatibility."""
        return self.retrieve_by_text(str(query_input), top_k=top_k, distance_threshold=distance_threshold)
