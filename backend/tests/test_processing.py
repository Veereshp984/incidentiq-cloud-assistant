from ingestion.chunker import split_text

from backend.ingestion.process_documents import process_documents


documents = process_documents("../data")

total_chunks = 0

for doc in documents:
    chunk_count = len(doc["chunks"])
    total_chunks += chunk_count
    
    print(f"{doc["title"]}: {chunk_count} chunks")
    
print("\nTotal documents:", len(documents))
print("Total chunks:", total_chunks)