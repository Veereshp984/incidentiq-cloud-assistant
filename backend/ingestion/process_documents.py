from ingestion.loader import load_markdown_files
from ingestion.chunker import split_text
from ingestion.embedder import generate_embeddings

def process_documents(directory):
    documents = load_markdown_files(directory)
    
    process_documents = []
    
    for doc in documents:
        chunks = split_text(doc["content"])
       
        processed_chunks = []
        
        for index , chunk in enumerate(chunks):
            embedding = generate_embeddings(chunk)
            
            processed_chunks.append({
                "chunk_index":index,
                "content":chunk,
                "embedding":embedding
            })
            
        process_document = {
            "title":doc["title"],
            "file_path":doc["file_path"],
            "chunks":processed_chunks
        }
        
        process_documents.append(process_document)
        
    return process_documents