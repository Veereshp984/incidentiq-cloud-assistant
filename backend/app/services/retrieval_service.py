from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.services.query_processor import preprocess_query
from app.models import DocumentChunk
from ingestion.embedder import generate_embeddings
from app.services.reranker_service import rerank_documents

def search_similar_chunks(query:str,db:Session ,top_k=5):
    query_embedding = generate_embeddings(query)
    
    statement = (
        select(DocumentChunk)
        .order_by(
            DocumentChunk.embedding.cosine_distance(query_embedding)
        )
        .limit(top_k)
    )
    
    results = db.scalars(statement).all()
    
    return results



def search_keyword_chunks(query:str,db:Session,top_k:5):
    search_vector = func.to_tsvector(
        'english',
        DocumentChunk.content
    )
    
    processed_query = preprocess_query(query)
    
    search_query = func.websearch_to_tsquery(
        'english',
        processed_query
    )
    
    statement = (
        select(DocumentChunk)
        .where(search_vector.op("@@")(search_query))
        .order_by(
            func.ts_rank(search_vector,search_query).desc()
        )
        .limit(top_k)
    )
    
    results = db.scalars(statement).all()
    
    return results




def reciprocal_rank_fusion(
    vector_results,
    keyword_results,
    k=60
):
    scores = {}
    
    for rank, chunk in enumerate(vector_results, start=1):
        chunk_id = chunk.id
        
        scores[chunk_id] = scores.get(chunk_id,0)+(1/(k + rank))
        
    for rank, chunk in enumerate(keyword_results, start=1):
        chunk_id = chunk.id
            
        scores[chunk_id] = scores.get(chunk_id,0) + (1 / (k + rank))
            
    ranked_chunks = sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True
        )
            
    return ranked_chunks




def hybrid_search(query:str,db:Session,top_k=5):
    vector_results = search_similar_chunks(
        query,db,top_k
    )
    
    keyword_results = search_keyword_chunks(
        query,db,top_k
    )
    
    ranked_results=reciprocal_rank_fusion(vector_results,keyword_results)
    
    chunks_by_id = {
        chunk.id : chunk
        for chunk in vector_results +  keyword_results
    }
    
    candidate_results = []
    
    for chunk_id,score in ranked_results[:top_k]:
        candidate_results.append({
            "chunk":chunks_by_id[chunk_id],
            "score":score
        })
        
    documents = [
        result["chunk"].content
        for result in candidate_results
    ]
    
    reranked_documents = rerank_documents(
        query,
        documents
    )
    
    final_results = []
    
    for document , relevance_score in reranked_documents:
        for result in candidate_results:
            if result["chunk"].content ==  document:
                final_results.append({
                    "chunk":result["chunk"],
                    "rrf_score":result["score"],
                    "reranker_score":float(relevance_score)
                })
                break
        
        
    return final_results