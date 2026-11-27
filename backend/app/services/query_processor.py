import re 


def preprocess_query(query:str):
    words = re.findall(r"[a-zA-Z0-9_]+", query)
    
    stop_words = {
        "what", "is", "are", "the", "a", "an",
        "in", "on", "of", "to", "how", "why",
        "does", "do", "can", "could", "would",
        "should", "what", "causes", "cause"
    }
    
    
    keywords = [
        word for word in words
        if word.lower() not in stop_words
    ]
    
    processed_query = " OR ".join(keywords)
    
    return processed_query