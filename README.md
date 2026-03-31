# 🎙️ STT Evaluation & Improvement System

A minimal, clean, production-quality Speech-to-Text (STT) evaluation and improvement system built with Python.

## 🎯 Project Overview

This tool provides a complete pipeline to:
1. **Transcribe** audio using the advanced **faster-whisper** model.
2. **Improve** results using a dictionary-based post-processing layer.
3. **Evaluate** transcription quality using Word Error Rate (**WER**) via **jiwer**.
4. **Analyze** errors to identify common misinterpretations.

## 🏗️ Architecture

```text
Streamlit (Frontend)  <--->  FastAPI (Backend)  <--->  faster-whisper (STT Engine)
        |                         |
        |                         +---> Improvement Layer (Post-processing)
        |                         +---> Evaluation Layer (jiwer/WER)
        +---> Data Visualization
```

## 🛠️ Tech Stack

- **Backend:** FastAPI (Python 3.10+)
- **Frontend:** Streamlit
- **STT:** `faster-whisper` (local model)
- **Evaluation:** `jiwer`
- **Config:** `python-dotenv`

## 🚀 Setup & Execution

### 1. Install Dependencies
Ensure you have Python 3.10+ installed.

```bash
pip install -r requirements.txt
```

### 2. Configure Environment
Check the `.env` file for settings:
- `MODEL_SIZE=base` (or `small`, `medium`)
- `DEVICE=cpu` (set to `cuda` if you have a GPU)

### 3. Run the System
Use the provided script to start both the backend and frontend:

```bash
# On Linux/MacOS
bash run.sh

# Or manually:
# Terminal 1: uvicorn app.main:app --port 8000
# Terminal 2: streamlit run streamlit_app/ui.py
```

## 📊 Modules

- `app/stt`: Transcription engine.
- `app/evaluation`: WER computation.
- `app/improvement`: Text normalization and correction rules.
- `app/analysis`: Alignment and mismatch extraction.

## ⚡ Streaming Demo

The UI includes a "Live Demo" simulation that demonstrates how chunked audio processing would function in a real-time environment.

## 📈 Improving WER

The improvement layer reduces WER by:
- Normalizing case.
- Fixing common STT phonetic misinterpretations.
- Correcting punctuation spacing.
