from backend.ingestion.process_documents import process_documents

from app.services.document_service import save_processed_documents

from app.db.session import SessionLocal

documents = process_documents("../data")

db = SessionLocal()

try:
    save_processed_documents(documents,db)
    
finally:
    db.close()