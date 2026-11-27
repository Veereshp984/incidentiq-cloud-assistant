from ingestion.embedder import generate_embeddings

sample_text = """
CrashLoopBackOff occurs when a Kubernetes container
repeatedly fails to start.
"""


embeddings = generate_embeddings(sample_text)

print("Embedding generated successfully.")
print("Dimenions: ",len(embeddings))
print("First 10 values:", embeddings[:10])