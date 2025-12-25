"""
Streamlit Frontend for Voice AI Agent
Real-time voice input/output interface
"""

import streamlit as st
import os
import sys
import numpy as np
from pathlib import Path
import tempfile

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.voice_agent import VoiceAgent
from utils.audio import record_audio, save_audio, play_audio
from config.settings import APP_TITLE, APP_DESCRIPTION, SAMPLE_RATE, ELEVENLABS_VOICE_ID
import sounddevice as sd
from scipy.io import wavfile

# Create audio directory in project folder (not temp)
PROJECT_DIR = Path(__file__).parent.parent
AUDIO_DIR = os.path.join(PROJECT_DIR, "audio_files")
os.makedirs(AUDIO_DIR, exist_ok=True)


# Page configuration
st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #1f77b4;
        margin-bottom: 30px;
    }
    .info-box {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
    }
    .success-box {
        background-color: #d4edda;
        padding: 15px;
        border-radius: 8px;
        color: #155724;
        margin: 10px 0;
    }
    .error-box {
        background-color: #f8d7da;
        padding: 15px;
        border-radius: 8px;
        color: #721c24;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "agent" not in st.session_state:
    with st.spinner("Initializing Voice AI Agent... Loading Whisper model (first time only)"):
        try:
            st.session_state.agent = VoiceAgent(
                system_prompt="You are a helpful AI assistant. Keep responses concise and natural for voice conversation."
            )
            st.success("✓ Voice AI Agent ready!")
        except Exception as e:
            st.error(f"Error initializing agent: {str(e)}")
            st.warning("Make sure you have internet connection for first-time Whisper model download (~2.7GB)")
            st.stop()

if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []

if "recording" not in st.session_state:
    st.session_state.recording = False


# Main title
st.markdown(f"<h1 class='main-header'>🎤 {APP_TITLE}</h1>", unsafe_allow_html=True)
st.markdown(f"<p style='text-align: center; color: gray;'>{APP_DESCRIPTION}</p>", unsafe_allow_html=True)

# Sidebar configuration
with st.sidebar:
    st.header("⚙️ Settings")

    # System prompt customization
    st.subheader("System Prompt")
    custom_prompt = st.text_area(
        "Customize AI behavior:",
        value="You are a helpful AI assistant. Keep responses concise and natural for voice conversation.",
        height=100
    )

    if st.button("Update System Prompt"):
        st.session_state.agent.set_system_prompt(custom_prompt)
        st.success("System prompt updated!")

    # Conversation management
    st.subheader("Conversation")
    if st.button("🗑️ Clear Conversation History"):
        st.session_state.agent.clear_conversation()
        st.session_state.conversation_history = []
        st.success("Conversation cleared!")

    # Settings info
    st.info("💡 Tip: Clear conversation to start fresh or customize the AI's personality!")


# Main content
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("🎙️ Voice Input")

    # Recording controls
    col_rec1, col_rec2 = st.columns(2)

    with col_rec1:
        if st.button("🔴 Start Recording", key="record_btn"):
            st.session_state.recording = True
            progress_placeholder = st.empty()

            # Record audio (5 seconds)
            duration = 5
            st.info("🎤 Recording... Speak now! (5 seconds)")

            audio_data = sd.rec(
                int(duration * SAMPLE_RATE),
                samplerate=SAMPLE_RATE,
                channels=1,
                dtype='float32'
            )
            sd.wait()

            # Save audio with absolute path to persistent directory
            audio_file = os.path.join(AUDIO_DIR, "user_audio.wav")

            # Amplify and normalize
            max_val = np.max(np.abs(audio_data))
            if max_val > 0:
                # Amplify quiet audio
                audio_data_amplified = audio_data / max_val * 0.9  # Normalize to 0.9
                audio_data_amplified = np.clip(audio_data_amplified * 2.0, -1.0, 1.0)  # Amplify 2x with clipping
                audio_data_normalized = np.int16(audio_data_amplified * 32767)
            else:
                audio_data_normalized = np.int16(audio_data * 32767)

            # Save to file with verification
            try:
                wavfile.write(audio_file, SAMPLE_RATE, audio_data_normalized)
                # Give filesystem time to write
                import time
                time.sleep(0.5)
                # Verify file exists and has content
                if not os.path.exists(audio_file):
                    raise FileNotFoundError(f"Audio file not created at {audio_file}")
                file_size = os.path.getsize(audio_file)
                if file_size == 0:
                    raise ValueError("Audio file is empty")
                st.session_state.recording = False
                st.success(f"✓ Recording complete! ({file_size} bytes)")
            except Exception as e:
                st.session_state.recording = False
                st.error(f"Error saving audio: {str(e)}")
                st.stop()

            # Check if audio is too quiet
            if max_val < 0.01:
                st.warning("⚠️ Audio is very quiet. Speak louder or move microphone closer.")

            # Process the audio
            with st.spinner("🔄 Processing your voice..."):
                result = st.session_state.agent.process_voice_input(audio_file)

                if result["success"]:
                    # Add to conversation history
                    st.session_state.conversation_history.append({
                        "user": result["transcription"],
                        "assistant": result["response"]
                    })

                    # Display results
                    st.markdown(
                        f"<div class='success-box'><b>✓ Processed Successfully</b></div>",
                        unsafe_allow_html=True
                    )

                else:
                    st.error(f"Error: {result['error']}")

    with col_rec2:
        st.write("")  # Spacing
        st.write("")  # Spacing
        if st.button("Upload Audio File"):
            st.info("Upload audio file from below")


    # Audio file upload
    st.write("")
    uploaded_file = st.file_uploader(
        "Or upload an audio file:",
        type=["wav", "mp3", "m4a"]
    )

    if uploaded_file is not None:
        with st.spinner("Processing audio file..."):
            # Save uploaded file to persistent directory
            uploaded_audio_file = os.path.join(AUDIO_DIR, "uploaded_audio.wav")

            with open(uploaded_audio_file, "wb") as f:
                f.write(uploaded_file.getbuffer())

            result = st.session_state.agent.process_voice_input(uploaded_audio_file)

            if result["success"]:
                st.session_state.conversation_history.append({
                    "user": result["transcription"],
                    "assistant": result["response"]
                })
                st.success("File processed!")
            else:
                st.error(f"Error: {result['error']}")


with col2:
    st.subheader("🔊 Response")

    if st.session_state.conversation_history:
        latest = st.session_state.conversation_history[-1]

        st.write("**Your input:**")
        st.info(latest["user"])

        st.write("**AI Response:**")
        st.success(latest["assistant"])

        # Play audio response
        response_audio_path = os.path.join(AUDIO_DIR, "response.mp3")
        if os.path.exists(response_audio_path):
            st.audio(response_audio_path, format="audio/mp3")
            col_play1, col_play2 = st.columns(2)
            with col_play1:
                if st.button("🔊 Play Response"):
                    st.info("Playing audio response...")

    else:
        st.markdown(
            """
            <div class='info-box'>
                <h4>👂 How to use:</h4>
                <ol>
                    <li>Click "Start Recording" and speak your question</li>
                    <li>AI will transcribe and understand your speech</li>
                    <li>Get natural voice response back</li>
                </ol>
            </div>
            """,
            unsafe_allow_html=True
        )


# Conversation history in expander
if st.session_state.conversation_history:
    st.divider()
    with st.expander(f"📝 Conversation History ({len(st.session_state.conversation_history)} messages)"):
        for i, msg in enumerate(st.session_state.conversation_history, 1):
            st.markdown(f"**Turn {i}:**")
            st.write(f"👤 You: {msg['user']}")
            st.write(f"🤖 AI: {msg['assistant']}")
            st.divider()


# Footer
st.divider()
st.markdown("""
---
**Voice AI Agent** | Powered by Local Whisper + Groq + ElevenLabs
- 🎤 Speech Recognition: Local Whisper (OpenAI) - Offline
- 🧠 AI Brain: Groq LLaMA 3.1 Instant
- 🔊 Voice Synthesis: ElevenLabs (Natural Voice)
""")
