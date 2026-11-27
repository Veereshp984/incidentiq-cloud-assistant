import ollama
response = ollama.embed(
    model="nomic-embed-text",
    input="Kubernetes pod is experiencing CrashLoopBackOf"
)

embeddings = response["embeddings"][0]
print("Embedding generated successfully!")
print("Dimensions:", len(embeddings))
print("First 10 values:", embeddings[:10])