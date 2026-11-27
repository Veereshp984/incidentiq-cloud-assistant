from ingestion.chunker import split_text

sample_text = """
Kubernetes is a container orchestration platform.
""" * 40

chunks = split_text(sample_text)

print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks):
    print(f"\nChunk {index}")
    print("Characters:", len(chunk))
    print("First 50 characters:", chunk[:50])
    print("Last 50 characters:", chunk[-50:])