from sklearn.metrics.pairwise import cosine_similarity
from .features import get_extractor

def evaluate_relevance(text, topic):
    """
    Evaluates relevance of the argument to the provided topic.
    Returns score (0-1) and feedback. If topic is missing, returns 1.0 (N/A)
    """
    if not topic or not topic.strip():
        # Without a topic, we assume perfect relevance
        return 1.0, ["- No topic provided, so relevance could not be verified."]
        
    extractor = get_extractor()
    text_emb = extractor.encode_text(text)
    topic_emb = extractor.encode_text(topic)
    
    sim = cosine_similarity([text_emb], [topic_emb])[0][0]
    
    # Cosine similarity for all-MiniLM-L6-v2 is generally between 0 and 1 here.
    # > 0.3 is usually solidly related.
    score = min(1.0, max(0.0, float(sim) / 0.5))
    
    details = []
    if sim < 0.15:
        details.append(f"- The argument seems off-topic. Try to directly address '{topic}'.")
    elif sim < 0.3:
        details.append("- The argument is only tangentially related to the topic. Clarify your central point.")
    else:
        details.append("+ The argument stays highly relevant to the given topic.")
        
    return score, details
