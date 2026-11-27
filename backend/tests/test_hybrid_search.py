
from app.services.retrieval_service import hybrid_search
from app.db.session import SessionLocal

db = SessionLocal()

try:
    question = "What causes CrashLoopBackOff in Kubernetes?"

    results = hybrid_search(question, db, top_k=5)

    print("User Question:", question)
    print("\nFinal Reranked Results:", len(results))

    for rank, result in enumerate(results, start=1):

        chunk = result["chunk"]

        print(f"\nRank: {rank}")
        print("Document ID:", chunk.document_id)
        print("Chunk ID:", chunk.id)
        print("RRF Score:", round(result["rrf_score"], 5))
        print("BGE Score:", round(result["reranker_score"], 5))
        print("Content:", chunk.content[:300])

finally:
    db.close()
