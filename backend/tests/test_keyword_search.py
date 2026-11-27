from app.services.retrieval_service import search_keyword_chunks
from app.db.session import SessionLocal

db = SessionLocal()


try:
    question = "What causes CrashLoopBackOff in Kubernetes?"
    
    results = search_keyword_chunks(
        question,
        db,
        top_k=5
    )
    
    print("User Question:", question)
    print("\nRetrieved Results:",len(results))
    
    
    for index, chunk in enumerate(results, start =1):
        print(f"\nResult {index}")
        print("Document ID:", chunk.document_id)
        print("Chunk Index:",chunk.chunk_index)
        print("Content:", chunk.content[:300])
        
finally:
    db.close()