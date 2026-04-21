from .features import get_extractor

def evaluate_persuasiveness(text):
    """
    Evaluates persuasiveness using sentiment polarity and subjectivity.
    Ideal arguments are not purely objective (which is just stating facts) 
    and not purely subjective (which is just an opinion/rant).
    """
    extractor = get_extractor()
    polarity, subjectivity = extractor.get_sentiment(text)
    
    # Ideally subjectivity should be balanced (0.3 to 0.7)
    # Too objective = 0.0 -> informative, not persuasive
    # Too subjective = 1.0 -> opinionated, might alienate readers
    
    # Score penalty if extreme
    if 0.3 <= subjectivity <= 0.8:
        score = 0.9 # Great balance
    else:
        score = 1.0 - abs(0.5 - subjectivity) # the further from 0.5, the lower (roughly)
        
    details = []
    if subjectivity < 0.2:
        details.append("- The text is very objective. Try adding some persuasive or rhetorical elements to engage the reader.")
    elif subjectivity > 0.8:
        details.append("- The text is highly subjective and opinionated. Try grounding it with more neutral, factual phrasing.")
    else:
        details.append("+ Good balance of objective facts and persuasive tone.")
        
    return score, details
