import re

# Common STT errors and their corrections
COMMON_FIXES = {
    "i ": "I ",
    " i'm": " I'm",
    " dont": " don't",
    " cant": " can't",
    " wont": " won't",
    " hes": " he's",
    " shes": " she's",
    " lets": " let's",
    " thats": " that's",
    " heres": " here's",
    " theres": " there's",
    " whos": " who's",
    " whats": " what's",
    " wheres": " where's",
    " whens": " when's",
    " whys": " why's",
    " hows": " how's",
}

def apply_post_processing(text: str) -> str:
    """
    Applies simple post-processing to improve transcription quality.
    """
    if not text:
        return ""

    # 1. Lowercasing normalization (optional, depending on use case)
    # For general WER, case normalization is common
    processed = text.strip()

    # 2. Basic punctuation fixes (ensure space after period/comma)
    processed = re.sub(r'([.,!?])(?=[^\s])', r'\1 ', processed)

    # 3. Dictionary-based corrections
    for error, correction in COMMON_FIXES.items():
        # Case insensitive replacement for common fixes
        processed = re.sub(re.escape(error), correction, processed, flags=re.IGNORECASE)

    # 4. Remove redundant spaces
    processed = re.sub(r'\s+', ' ', processed).strip()

    return processed
