import os
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional, List
from typing import Dict, Any

from app.stt.transcribe import transcribe_audio
from app.evaluation.wer import calculate_wer
from app.improvement.post_process import apply_post_processing
from app.analysis.error_analysis import analyze_errors
from app.utils.audio import save_audio, convert_to_wav
from app.utils.logger import get_logger

logger = get_logger(__name__)

app = FastAPI(title="STT Evaluation API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    """
    Endpoint for transcribing audio.
    """
    try:
        # Save uploaded file
        content = await file.read()
        temp_path = save_audio(content, file.filename)
        
        # Convert to standard wav if necessary
        processed_path = f"temp/processed_{file.filename}.wav"
        wav_path = convert_to_wav(temp_path, processed_path)
        
        # Transcribe
        raw_text = transcribe_audio(wav_path)
        
        # Apply improvement
        improved_text = apply_post_processing(raw_text)
        
        # Cleanup
        if os.path.exists(temp_path): os.remove(temp_path)
        if os.path.exists(processed_path): os.remove(processed_path)
        
        return {
            "raw_transcription": raw_text,
            "improved_transcription": improved_text
        }
        
    except Exception as e:
        logger.error(f"Error in /transcribe: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/evaluate")
async def evaluate(
    file: UploadFile = File(...), 
    ground_truth: str = Form(...)
):
    """
    Endpoint for evaluating transcription quality.
    """
    try:
        # Save and transcribe
        content = await file.read()
        temp_path = save_audio(content, file.filename)
        processed_path = f"temp/processed_{file.filename}.wav"
        wav_path = convert_to_wav(temp_path, processed_path)
        
        raw_text = transcribe_audio(wav_path)
        improved_text = apply_post_processing(raw_text)
        
        # Compute WER
        baseline_wer = calculate_wer(ground_truth, raw_text)
        improved_wer = calculate_wer(ground_truth, improved_text)
        
        # Analyze errors
        errors = analyze_errors(ground_truth, raw_text)
        
        # Cleanup
        if os.path.exists(temp_path): os.remove(temp_path)
        if os.path.exists(processed_path): os.remove(processed_path)
        
        return {
            "raw_transcription": raw_text,
            "improved_transcription": improved_text,
            "baseline_wer": baseline_wer,
            "improved_wer": improved_wer,
            "errors": errors
        }
        
    except Exception as e:
        logger.error(f"Error in /evaluate: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
