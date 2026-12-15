import unittest
from Pipeline.retrieval.retriever import RetrievedChunk
from Pipeline.retrieval.rrf_fusion import reciprocal_rank_fusion

def create_dummy_chunk(chunk_id: str, title: str) -> RetrievedChunk:
    return RetrievedChunk(
        chunk_id=chunk_id,
        text=f"Text for {title}",
        similarity_score=0.85,
        cosine_distance=0.15,
        re_rank_score=0.85,
        entity_match_hits=[],
        cancer_type="Cervical Cancer",
        chunk_type="Treatment",
        clinical_stage="Stage IIB",
        treatment_modality="Chemoradiotherapy",
        drugs_mentioned="Cisplatin",
        dosages_regimens="40 mg/m2 weekly",
        procedures="Brachytherapy",
        source_document="NCCN Cervical Cancer",
        source_page="Page 12",
        section_heading="Management of Locally Advanced Disease",
        issuing_authority="NCCN",
        source_reference="NCCN Guidelines (Page 12)",
        raw_metadata={}
    )

class TestRRFFusion(unittest.TestCase):
    def test_rrf_scoring_and_ranking(self):
        c1 = create_dummy_chunk("c1", "Chunk 1")
        c2 = create_dummy_chunk("c2", "Chunk 2")
        c3 = create_dummy_chunk("c3", "Chunk 3")

        # List 1: c1 (rank 1), c2 (rank 2)
        # List 2: c2 (rank 1), c3 (rank 2)
        list1 = [c1, c2]
        list2 = [c2, c3]

        fused = reciprocal_rank_fusion([list1, list2], k_rrf=60)

        # Expected:
        # c2 score = (1/62) + (1/61)
        # c1 score = (1/61)
        # c3 score = (1/62)
        # c2 should be rank 1 because it appeared in both lists!
        self.assertEqual(fused[0][0].chunk_id, "c2")
        self.assertEqual(fused[1][0].chunk_id, "c1")
        self.assertEqual(fused[2][0].chunk_id, "c3")

        # Check provenance
        self.assertEqual(fused[0][2]["raw_query"], 2)
        self.assertEqual(fused[0][2]["rewritten_query"], 1)

if __name__ == "__main__":
    unittest.main()
