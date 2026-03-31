import jiwer
from typing import List, Dict, Any

def analyze_errors(ground_truth: str, hypothesis: str) -> List[Dict[str, Any]]:
    """
    Analyzes errors between ground truth and hypothesis.
    Returns a list of error details.
    """
    if not ground_truth or not hypothesis:
        return []

    # jiwer.process_words returns a transformation object with detailed alignment
    out = jiwer.process_words(ground_truth, hypothesis)
    
    errors = []
    # Alignment is a list of AlignmentChunk objects
    for chunk in out.alignments[0]:
        if chunk.type != "equal":
            # Extract the actual words from ground_truth and hypothesis using indices
            ref_words = out.references[0][chunk.ref_start_idx:chunk.ref_end_idx]
            hyp_words = out.hypotheses[0][chunk.hyp_start_idx:chunk.hyp_end_idx]
            
            errors.append({
                "type": chunk.type, # 'substitute', 'delete', 'insert'
                "expected": " ".join(ref_words),
                "predicted": " ".join(hyp_words)
            })
            
    return errors
