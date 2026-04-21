from .features import get_extractor

# List of fallacies to detect via zero-shot classification
FALLACIES = [
    "ad hominem attack",
    "straw man argument",
    "false cause",
    "generalization",
    "logical and well-reasoned argument" # The 'null' class to absorb healthy arguments
]

def detect_fallacy(text):
    """
    Uses Zero-Shot Classification to detect potential logical fallacies.
    """
    extractor = get_extractor()
    result = extractor.zero_shot(text, candidate_labels=FALLACIES)
    
    # result['labels'] is sorted by probability descending
    top_label = result['labels'][0]
    top_score = result['scores'][0]
    
    # If the top predicted category is NOT the well-reasoned argument, and confidence is decent
    score = 1.0
    details = []
    
    if top_label != "logical and well-reasoned argument" and top_score > 0.4:
        score = max(0.0, 1.0 - (top_score + 0.2)) # Penalize heavily for fallacies
        details.append(f"- Warning: Potential logical fallacy detected ('{top_label}' with {top_score:.0%} confidence). Ensure your argument attacks the issue, not people, and avoids hasty leaps in logic.")
    else:
        details.append("+ No obvious logical fallacies detected.")
        score = 1.0 # Perfect score for fallacy category (meaning no fallacies)
        
    return score, details
