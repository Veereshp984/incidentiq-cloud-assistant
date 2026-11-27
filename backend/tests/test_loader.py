from ingestion.loader import load_markdown_files

documents = load_markdown_files("../data")

print("Total documents loaded:", len(documents))

for doc in documents:
    print("\n Title:", doc["title"])
    print("File:",doc["file_path"])
    print("Content length:",len(doc["content"]))