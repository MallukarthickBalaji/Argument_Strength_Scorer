def evaluate_structure(doc, sentences):
    """
    Evaluates the logical structure of the argument.
    Looks for the presence of claims, reasons, evidence, and conclusions.
    Returns a score (0-1) and feedback details.
    """
    if not sentences:
        return 0.0, "The argument is empty or too short."
        
    text_lower = doc.text.lower()
    
    # Simple heuristic-based discourse markers
    reason_markers = ['because', 'since', 'due to', 'the reason', 'as a result', 'given that']
    evidence_markers = ['for example', 'such as', 'for instance', 'according to', 'study shows', 'research', 'evidence']
    conclusion_markers = ['therefore', 'thus', 'in conclusion', 'to sum up', 'hence', 'ultimately', 'consequently', 'as a result']
    
    has_reason = any(marker in text_lower for marker in reason_markers)
    has_evidence = any(marker in text_lower for marker in evidence_markers)
    has_conclusion = any(marker in text_lower for marker in conclusion_markers)
    
    score = 0.4  # Base score for just having text (assumed to contain a claim)
    if has_reason: score += 0.2
    if has_evidence: score += 0.2
    if has_conclusion: score += 0.2
    
    details = []
    if not has_reason:
        details.append("- Consider adding explicit reasons linking your claims (e.g., 'because', 'since').")
    if not has_evidence:
        details.append("- Provide examples or evidence to back up your points (e.g., 'for example', 'according to').")
    if not has_conclusion:
        details.append("- Wrap up your argument with a clear conclusion (e.g., 'therefore', 'in conclusion').")
        
    if not details:
        details.append("+ Great job! Your argument has a clear logical structure (claim, reasoning, and conclusion).")
        
    return score, details
