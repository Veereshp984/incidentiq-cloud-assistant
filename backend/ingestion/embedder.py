import ollama

def generate_embeddings(text):
    response = ollama.embed(
        model="nomic-embed-text",
        input=text
    )
    
    embedding = response["embeddings"][0]
    
    return embedding