from jiwer import wer
from app.utils.logger import get_logger

logger = get_logger(__name__)

def calculate_wer(ground_truth: str, hypothesis: str) -> float:
    """
    Calculates the Word Error Rate (WER).
    """
    if not ground_truth or not hypothesis:
        logger.warning("Ground truth or hypothesis is empty.")
        return 1.0 if not ground_truth and hypothesis or ground_truth and not hypothesis else 0.0
    
    try:
        score = wer(ground_truth, hypothesis)
        return float(score)
    except Exception as e:
        logger.error(f"WER calculation error: {e}")
        return 1.0
