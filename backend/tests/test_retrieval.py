from app.services.retrieval_service import search_similar_chunks
from app.db.session import SessionLocal


# Create a database session
db = SessionLocal()

try:
    # Engineer's question
    question = "What causes CrashLoopBackOff in Kubernetes?"

    # Retrieve the 5 most relevant chunks
    results = search_similar_chunks(question, db, top_k=5)

    print("User Question:", question)
    print("\nRetrieved Results:", len(results))

    for index, chunk in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Document ID:", chunk.document_id)
        print("Chunk Index:", chunk.chunk_index)
        print("Content:", chunk.content[:300])

finally:
    db.close()