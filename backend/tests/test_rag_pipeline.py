
from app.services.retrieval_service import hybrid_search
from app.services.llm_service import generate_rag_answer
from app.db.session import SessionLocal

db = SessionLocal()

try:
    question = "What causes CrashLoopBackOff in Kubernetes?"

    print("User Question:", question)

    results = hybrid_search(question, db, top_k=5)

    print("\nRetrieved chunks:", len(results))

    answer = generate_rag_answer(question, results)

    print("\nAI Generated Answer:\n")
    print(answer)

finally:
    db.close()
