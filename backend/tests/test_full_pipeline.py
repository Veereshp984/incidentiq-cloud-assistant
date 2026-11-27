from backend.ingestion.process_documents import process_documents

documents = process_documents("../data")

total_chunks = 0

for doc in documents:
    for chunk in doc["chunks"]:
        total_chunks +=1
        
        if total_chunks == 1:
            print("First document:", doc["title"])
            print("First chunk:",chunk["content"][:100])
            print("Embedding dimensions:",len(chunk["embedding"]))
            
            
            
print("\n Total documents:",len(documents))
print("Total embedded chunks:",total_chunks)