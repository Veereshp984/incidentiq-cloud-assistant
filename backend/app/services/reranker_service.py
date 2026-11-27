from sentence_transformers import CrossEncoder

reranker = CrossEncoder("BAAI/bge-reranker-base")


def rerank_documents(query:str,documents:list):
    pairs=[ [query,doc] for doc in documents]
    scores = reranker.predict(pairs)
    
    ranked_documents = sorted(
        zip(documents,scores),
        key=lambda item:item[1],
        reverse = True
    )
    
    return ranked_documents