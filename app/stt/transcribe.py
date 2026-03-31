import os
from app.stt.whisper_model import get_model
from app.utils.logger import get_logger

logger = get_logger(__name__)

def transcribe_audio(audio_path: str) -> str:
    """
    Transcribes audio from a given path.
    """
    if not os.path.exists(audio_path):
        logger.error(f"Audio path {audio_path} does not exist.")
        return ""
    
    try:
        model = get_model()
        segments, info = model.transcribe(audio_path, beam_size=5)
        
        logger.info(f"Transcribed audio with language detection: {info.language} probability {info.language_probability}")
        
        transcription = " ".join([segment.text for segment in segments]).strip()
        return transcription
        
    except Exception as e:
        logger.error(f"Transcription error: {e}")
        return f"Error: {str(e)}"
