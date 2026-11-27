from pathlib import Path

def load_markdown_files(directory):
    documents = []
    
    folder_path = Path(directory)
    
    for file_path in folder_path.rglob("*.md"):
        content = file_path.read_text(encoding="utf-8")
        
        document = {
            "title":file_path.stem,
            "file_path":str(file_path),
            "content":content
            
        }
        
        documents.append(document)
        
    return documents
    