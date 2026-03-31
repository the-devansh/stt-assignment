import os
import subprocess
from app.utils.logger import get_logger

logger = get_logger(__name__)

def convert_to_wav(input_path: str, output_path: str):
    """
    Converts audio files to standard format for transcription using ffmpeg (if available)
    or just returns the path if it's already compatible.
    """
    if input_path.endswith(".wav"):
        return input_path
        
    try:
        # We try to use ffmpeg to convert to a standard 16kHz mono wav
        cmd = [
            "ffmpeg", "-i", input_path,
            "-ar", "16000", "-ac", "1",
            "-y", output_path
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return output_path
    except Exception as e:
        logger.error(f"Error converting audio {input_path}: {e}")
        return input_path

def save_audio(file_content: bytes, filename: str) -> str:
    temp_dir = "temp"
    if not os.path.exists(temp_dir):
        os.makedirs(temp_dir)
    
    file_path = os.path.join(temp_dir, filename)
    with open(file_path, "wb") as f:
        f.write(file_content)
    
    return file_path
