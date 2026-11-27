from app.services.reranker_service import rerank_documents

query = "What causes Kubernetes CrashLoopBackOff?"

documents = [
    "Docker containers use images to create and run containers.",
    "CrashLoopBackOff occurs when a Kubernetes container repeatedly fails to start.",
    "Kubernetes Services provide network access to a group of Pods.",
    "A container may repeatedly restart because of application errors or incorrect configuration."
]

results = rerank_documents(query,documents)

print("User Question:", query)
print("\nReranked Results:")

for rank, (document, score) in enumerate(results,start=1):
    print(f"\nRank: {rank}")
    print("Score:", round(float(score), 4))
    print("Document:", document)