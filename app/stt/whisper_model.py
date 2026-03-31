import os
from faster_whisper import WhisperModel
from app.utils.logger import get_logger
from dotenv import load_dotenv

load_dotenv()
logger = get_logger(__name__)

class WhisperModelWrapper:
    _instance = None
    
    def __init__(self):
        model_size = os.getenv("MODEL_SIZE", "base")
        device = os.getenv("DEVICE", "cpu")
        compute_type = os.getenv("COMPUTE_TYPE", "int8")
        
        logger.info(f"Loading Whisper model: {model_size} on {device} ({compute_type})")
        
        try:
            self.model = WhisperModel(
                model_size, 
                device=device, 
                compute_type=compute_type
            )
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            raise e

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = WhisperModelWrapper()
        return cls._instance

def get_model():
    return WhisperModelWrapper.get_instance().model
