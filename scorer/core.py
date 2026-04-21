from .features import get_extractor
from .structure import evaluate_structure
from .evidence import evaluate_evidence
from .coherence import evaluate_coherence
from .relevance import evaluate_relevance
from .persuasiveness import evaluate_persuasiveness
from .fallacy import detect_fallacy

def score_argument(text, topic=""):
    """
    Main orchestration function.
    Given an argument text, extracts features and runs all sub-scorers.
    Returns:
      total_score (float 0-1)
      category_scores (dict mapping category to float)
      suggestions (list of strings)
    """
    if not text or not text.strip():
        return 0.0, {}, ["Please provide an argument to score."]
        
    extractor = get_extractor()
    doc = extractor.parse_text(text)
    sentences = extractor.extract_sentences(doc)
    
    struct_score, struct_details = evaluate_structure(doc, sentences)
    evid_score, evid_details = evaluate_evidence(doc)
    coh_score, coh_details = evaluate_coherence(sentences)
    rel_score, rel_details = evaluate_relevance(text, topic)
    pers_score, pers_details = evaluate_persuasiveness(text)
    fallacy_score, fallacy_details = detect_fallacy(text)
    
    # Weights for each component
    weights = {
        "Structure": 0.25,
        "Evidence": 0.20,
        "Coherence": 0.15,
        "Relevance": 0.15,
        "Persuasiveness": 0.10,
        "Fallacy Avoidance": 0.15
    }
    
    category_scores = {
        "Structure": struct_score,
        "Evidence": evid_score,
        "Coherence": coh_score,
        "Relevance": rel_score,
        "Persuasiveness": pers_score,
        "Fallacy Avoidance": fallacy_score
    }
    
    total_score = sum(score * weights[cat] for cat, score in category_scores.items())
    
    all_suggestions = struct_details + evid_details + coh_details + rel_details + pers_details + fallacy_details
    
    return total_score, category_scores, all_suggestions
