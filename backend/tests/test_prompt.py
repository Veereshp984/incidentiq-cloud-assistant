from app.services.retrieval_service import hybrid_search
from app.services.llm_service import build_prompt
from app.db.session import SessionLocal

db = SessionLocal()

try:
    question = "What causes CrashLoopBackOff in Kubernetes?"

    results = hybrid_search(question, db, top_k=5)

    prompt = build_prompt(question, results)

    print("Generated Prompt:\n")
    print(prompt)
    
finally:
    db.close()