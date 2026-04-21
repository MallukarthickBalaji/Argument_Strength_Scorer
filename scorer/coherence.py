import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from .features import get_extractor

def evaluate_coherence(sentences):
    """
    Evaluates the flow and coherence by checking the cosine similarity
    between adjacent sentences using sentence embeddings.
    """
    if not sentences or len(sentences) < 2:
        return 0.5, ["- Need at least two sentences to evaluate logical flow and coherence."]
        
    extractor = get_extractor()
    embeddings = extractor.encode_sentences(sentences)
    
    similarities = []
    for i in range(len(embeddings) - 1):
        # Calculate cosine similarity between adj sentences
        # Reshape for sklearn
        sim = cosine_similarity([embeddings[i]], [embeddings[i+1]])[0][0]
        similarities.append(sim)
        
    # Average similarity
    avg_sim = float(np.mean(similarities))
    
    # Ideally, adjacent sentences share *some* context but aren't identical.
    # Scores between 0.2 and 0.8 are generally healthy.
    # Very low means jumping topics rapidly.
    
    # Scale coherence to 0-1 nicely
    # Let's say optimal avg_sim is around 0.4. Range [--0.1 to 0.7++]
    score = min(1.0, max(0.0, (avg_sim + 0.1) / 0.7))
    
    details = []
    if avg_sim < 0.15:
        details.append("- Sentences seem disconnected. Try using transition words (e.g., 'however', 'furthermore') or ensuring each sentence connects to the previous one.")
    elif avg_sim > 0.8:
        details.append("- High repetition detected. You might be repeating the same point across multiple sentences.")
    else:
        details.append("+ Good logical flow and smooth transitions between sentences.")
        
    return score, details
