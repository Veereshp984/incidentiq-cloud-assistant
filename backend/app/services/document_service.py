from sqlalchemy.orm import Session

from app.models import Document, DocumentChunk

def save_processed_documents(process_documents, db:Session):
    try:
        for doc in process_documents:
            
            document = Document (
                title = doc["title"],
                file_path = doc["file_path"]
            )
            
            db.add(document)
            db.flush()
            
            for chunk in doc["chunks"]:
                
                document_chunk = DocumentChunk(
                    document_id = document.id,
                    chunk_index = chunk["chunk_index"],
                    content = chunk["content"],
                    embedding = chunk["embedding"]
                )
                
                db.add(document_chunk)
                
        db.commit()
            
        print("Documents and chunks saved successfully")
        
    except Exception as e:
        db.rollback()
        print("Error saving documents:", e)
        raise        
        