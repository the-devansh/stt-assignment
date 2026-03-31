import streamlit as st
import requests
import os
import json
import time

# Page configuration
st.set_page_config(
    page_title="STT Evaluation & Improvement",
    page_icon="🎙️",
    layout="wide"
)

# Custom CSS for modern look
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
        color: #ffffff;
    }
    .stMetric {
        background-color: #1e2130;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #3e4150;
    }
    .stAlert {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# API URL
API_URL = "http://localhost:8000"

st.title("🎙️ Speech-to-Text Evaluation & Improvement")
st.markdown("---")

# Sidebar for configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    st.info("Ensure the FastAPI backend is running on localhost:8000")
    
    if st.button("🔄 Check Connection"):
        try:
            response = requests.get(f"{API_URL}/docs")
            if response.status_code == 200:
                st.success("Backend is running!")
        except Exception:
            st.error("Backend unreachable.")

# Tabs for different functions
tab1, tab2, tab3 = st.tabs(["📊 Evaluation", "📝 Transcription", "⚡ Live Demo (Simulation)"])

with tab1:
    st.header("Evaluation & Improvement")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        uploaded_file = st.file_uploader("Upload Audio File", type=["wav", "mp3", "m4a", "flac", "aac"])
        if uploaded_file:
            st.audio(uploaded_file, format="audio/wav")
            
    with col2:
        ground_truth = st.text_area("Input Ground Truth Text", placeholder="Type the expected transcript here...", height=150)
        
    if st.button("🚀 Run Evaluation", use_container_width=True):
        if not uploaded_file or not ground_truth:
            st.warning("Please upload a file and provide ground truth text.")
        else:
            with st.spinner("Analyzing audio... This may take a moment."):
                try:
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue())}
                    data = {"ground_truth": ground_truth}
                    
                    response = requests.post(f"{API_URL}/evaluate", files=files, data=data)
                    
                    if response.status_code == 200:
                        result = response.json()
                        
                        # Metrics
                        m1, m2, m3 = st.columns(3)
                        m1.metric("Baseline WER", f"{result['baseline_wer']:.2f}")
                        m2.metric("Improved WER", f"{result['improved_wer']:.2f}")
                        
                        improvement = (result['baseline_wer'] - result['improved_wer']) 
                        if improvement > 0:
                            m3.metric("Improvement", f"+{improvement:.2f}", delta_color="normal")
                        else:
                            m3.metric("Improvement", "None", delta_color="inverse")
                            
                        # Transcription comparisons
                        st.subheader("Results")
                        c1, c2 = st.columns(2)
                        with c1:
                            st.write("**Raw Transcription:**")
                            st.info(result['raw_transcription'])
                        with c2:
                            st.write("**Improved Transcription:**")
                            st.success(result['improved_transcription'])
                            
                        # Error analysis
                        st.subheader("Error Analysis")
                        if result['errors']:
                            for err in result['errors']:
                                with st.expander(f"Error: {err['type'].capitalize()}"):
                                    st.write(f"**Expected:** '{err['expected']}'")
                                    st.write(f"**Predicted:** '{err['predicted']}'")
                                    st.markdown(f"---")
                        else:
                            st.success("Perfect transcription! No errors found.")
                            
                    else:
                        st.error(f"Error from API: {response.text}")
                except Exception as e:
                    st.error(f"Failed to connect to backend: {str(e)}")

with tab2:
    st.header("Quick Transcription")
    uploaded_file_t = st.file_uploader("Upload Audio File for Transcription", type=["wav", "mp3", "m4a", "flac","aac"], key="transcribe_upload")
    
    if st.button("📝 Transcribe", use_container_width=True):
        if uploaded_file_t:
            with st.spinner("Transcribing..."):
                try:
                    files = {"file": (uploaded_file_t.name, uploaded_file_t.getvalue())}
                    response = requests.post(f"{API_URL}/transcribe", files=files)
                    
                    if response.status_code == 200:
                        res = response.json()
                        st.subheader("Improved Result")
                        st.write(res['improved_transcription'])
                        
                        with st.expander("Show Raw Transcription"):
                            st.write(res['raw_transcription'])
                    else:
                        st.error("Transcription failed.")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        else:
            st.warning("Upload a file first.")

with tab3:
    st.header("Streaming / Live Demo Simulation")
    st.markdown("""
    Since direct browser mic access varies, we simulate **chunked transcription** by processing short 5-second segments.
    """)
    
    # Simple simulated streaming
    rec_col1, rec_col2 = st.columns([1, 2])
    
    with rec_col1:
        st.info("Simulating live chunks...")
        if st.button("⏺️ Start Live Demo"):
            placeholder = st.empty()
            full_transcript = []
            
            # Simulated chunks
            for i in range(1, 4):
                with placeholder.container():
                    st.write(f"⏳ Processing chunk {i}...")
                    # Simulating a small delay
                    time.sleep(1)
                    # We'll just show the concept here
                    chunk_text = f"[Chunk {i} text simulated]"
                    full_transcript.append(chunk_text)
                    st.write(" ".join(full_transcript))
            
            st.success("Demo finished.")
            st.write("**Final Cumulative Transcription:**")
            st.write(" ".join(full_transcript))

# Footer
st.markdown("---")
st.caption("Built with FastAPI + Streamlit + faster-whisper")
