def evaluate_evidence(doc):
    """
    Evaluates evidence quality by looking for specific Named Entities 
    (dates, money, organizations, percentages) and objective nouns.
    Returns score (0-1) and feedback.
    """
    entities = [(ent.text, ent.label_) for ent in doc.ents]
    
    # Significant entities that usually denote hard evidence
    evidence_labels = {'DATE', 'MONEY', 'ORG', 'PERCENT', 'PERSON', 'QUANTITY'}
    found_evidence_types = set(ent_label for _, ent_label in entities if ent_label in evidence_labels)
    
    score = min(1.0, 0.3 + (len(found_evidence_types) * 0.2)) # Give base score, reward distinct types of evidence
    
    details = []
    if len(found_evidence_types) == 0:
        details.append("- Your argument lacks concrete verifiable entities (such as organizations, dates, statistics, or quantities).")
    elif len(found_evidence_types) < 3:
        details.append("- Consider adding more diverse evidence, like statistics (percentages) or specific references (organizations/people).")
    else:
        details.append(f"+ Good use of varied evidence types: {', '.join(found_evidence_types)}.")
        
    return score, details
