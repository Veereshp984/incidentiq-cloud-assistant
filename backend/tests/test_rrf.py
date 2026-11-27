from app.services.retrieval_service import reciprocal_rank_fusion

class MockChunk:
    def __init__(self, chunk_id):
        self.id = chunk_id


vector_results = [
    MockChunk(101),
    MockChunk(102),
    MockChunk(103)
]

keyword_results = [
    MockChunk(102),
    MockChunk(101),
    MockChunk(104)
]
ranked_chunks = reciprocal_rank_fusion(
    vector_results,
    keyword_results
)

print("Final RRF Rankings:")

for rank,(chunk_id, score) in enumerate(ranked_chunks, start=1):
    print(f"Rank: {rank}, Chunk ID: {chunk_id}, Score: {score:.5f}")