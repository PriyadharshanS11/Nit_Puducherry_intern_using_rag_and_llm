"""
Build Persistent ChromaDB Vector Database
Gynecological Oncology Clinical Information System

Reads: 02_Agentic_Chunks_Metadata/GYNECOLOGICAL_CANCER_MASTER_METADATA.csv (11,039 chunks)
Generates: Dense 384-d embeddings using all-MiniLM-L6-v2 ONNX
Persists: 03_ChromaDB_Vector_Database/
Collection: gynecological_cancer_rag (Cosine Distance)
"""

import os
import sys
import csv
import time
import argparse
import chromadb
from chromadb.utils import embedding_functions

PIPELINE_DIR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CSV_FILE = os.path.join(PIPELINE_DIR, "chunks", "GYNECOLOGICAL_CANCER_MASTER_METADATA.csv")
DB_DIR = os.path.join(PIPELINE_DIR, "embedding", "chroma_db")
COLLECTION_NAME = "gynecological_cancer_rag"

def build_vector_db(batch_size: int = 250, force: bool = False):
    print("=" * 80)
    print("      BUILDING PERSISTENT CHROMADB VECTOR DATABASE FOR ONCOLOGY RAG      ")
    print("=" * 80)
    print(f"Source Dataset:     {CSV_FILE}")
    print(f"Persistence Target: {DB_DIR}")
    print(f"Collection Name:    {COLLECTION_NAME}")
    print(f"Batch Size:         {batch_size}")
    print(f"Distance Metric:    Cosine (HNSW)")
    print("-" * 80)

    if not os.path.exists(CSV_FILE):
        print(f"ERROR: Dataset CSV not found at: {CSV_FILE}")
        sys.exit(1)

    os.makedirs(DB_DIR, exist_ok=True)

    print("[1/4] Initializing ChromaDB PersistentClient and Embedding Function...")
    client = chromadb.PersistentClient(path=DB_DIR)
    embedding_fn = embedding_functions.DefaultEmbeddingFunction()

    existing_collections = [c.name for c in client.list_collections()]
    if COLLECTION_NAME in existing_collections:
        if force:
            print(f"  • Existing collection '{COLLECTION_NAME}' found. --force specified: deleting...")
            client.delete_collection(name=COLLECTION_NAME)
            collection = client.create_collection(
                name=COLLECTION_NAME,
                embedding_function=embedding_fn,
                metadata={"hnsw:space": "cosine"}
            )
        else:
            collection = client.get_collection(
                name=COLLECTION_NAME,
                embedding_function=embedding_fn
            )
            count = collection.count()
            if count >= 11000:
                print(f"  • Collection '{COLLECTION_NAME}' already contains {count:,} records!")
                print("  • Database is already built. Use --force to rebuild if needed.")
                return
            else:
                print(f"  • Collection '{COLLECTION_NAME}' has partial count ({count:,}). Resuming/updating...")
    else:
        collection = client.create_collection(
            name=COLLECTION_NAME,
            embedding_function=embedding_fn,
            metadata={"hnsw:space": "cosine"}
        )

    print("[2/4] Reading clinical chunks and metadata from CSV...")
    records = []
    with open(CSV_FILE, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for idx, row in enumerate(reader, 1):
            chunk_id = (row.get("Chunk_ID") or f"CHUNK_{idx:05d}").strip()
            chunk_text = (row.get("Chunk_Text") or "").strip()
            if not chunk_text:
                continue

            token_count_raw = row.get("Token_Count", "0")
            token_count = int(token_count_raw) if token_count_raw and token_count_raw.isdigit() else 0

            meta = {
                "cancer_type": (row.get("Cancer_Type") or "Unknown").strip(),
                "chunk_type": (row.get("Chunk_Type") or "General").strip(),
                "clinical_stage": (row.get("Clinical_Stage") or "Not Specified").strip(),
                "treatment_modality": (row.get("Treatment_Modality") or "Not Specified").strip(),
                "anatomical_site": (row.get("Anatomical_Site") or "Not Specified").strip(),
                "issuing_authority": (row.get("Issuing_Authority") or "Standard Guideline").strip(),
                "source_document": (row.get("Source_Document") or "Unknown Document").strip(),
                "source_page": (row.get("Source_Page") or "Unknown Page").strip(),
                "section_heading": (row.get("Section_Heading") or "General").strip(),
                "breadcrumb_hierarchy": (row.get("Breadcrumb_Hierarchy") or "").strip(),
                "drugs_mentioned": (row.get("Drugs_Mentioned") or "None").strip(),
                "dosages_regimens": (row.get("Dosages_And_Regimens") or "None").strip(),
                "procedures": (row.get("Procedures") or "None").strip(),
                "clinical_summary": (row.get("Clinical_Summary") or "").strip(),
                "questions_answered": (row.get("Questions_Answered") or "").strip(),
                "token_count": token_count
            }

            records.append({
                "id": chunk_id,
                "document": chunk_text,
                "metadata": meta
            })

    total_records = len(records)
    print(f"  • Successfully parsed {total_records:,} clinical records with 16D metadata.")

    print(f"[3/4] Ingesting and embedding into ChromaDB in batches of {batch_size}...")
    start_time = time.perf_counter()
    num_batches = (total_records + batch_size - 1) // batch_size

    for b in range(num_batches):
        batch_start = b * batch_size
        batch_end = min(batch_start + batch_size, total_records)
        batch = records[batch_start:batch_end]

        b_ids = [r["id"] for r in batch]
        b_docs = [r["document"] for r in batch]
        b_metas = [r["metadata"] for r in batch]

        b_t0 = time.perf_counter()
        collection.upsert(
            ids=b_ids,
            documents=b_docs,
            metadatas=b_metas
        )
        b_elapsed = time.perf_counter() - b_t0

        processed = batch_end
        pct = (processed / total_records) * 100
        total_elapsed = time.perf_counter() - start_time
        rate = processed / total_elapsed if total_elapsed > 0 else 0
        rem_records = total_records - processed
        eta_sec = rem_records / rate if rate > 0 else 0

        print(
            f"  Batch {b+1:2d}/{num_batches:2d} | "
            f"Processed: {processed:5d}/{total_records:5d} ({pct:5.1f}%) | "
            f"Batch time: {b_elapsed:5.2f}s | "
            f"Rate: {rate:5.1f} rec/s | "
            f"ETA: {int(eta_sec // 60)}m {int(eta_sec % 60):02d}s"
        )

    total_time = time.perf_counter() - start_time
    print("-" * 80)
    print(f"[4/4] Ingestion Completed in {int(total_time // 60)}m {int(total_time % 60):02d}s!")
    final_count = collection.count()
    print(f"  • Verified Total Records in ChromaDB: {final_count:,}")
    print(f"  • Persistence Directory: {os.path.abspath(DB_DIR)}")
    print("=" * 80)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build ChromaDB vector database from master CSV")
    parser.add_argument("--batch_size", type=int, default=250, help="Batch size for embedding (default: 250)")
    parser.add_argument("--force", action="store_true", help="Delete and recreate collection if it already exists")
    args = parser.parse_args()

    build_vector_db(batch_size=args.batch_size, force=args.force)
