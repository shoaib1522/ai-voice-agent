import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

# Groq Configuration (for LLM only)
GROQ_LLM_MODEL = "llama-3.1-8b-instant"  # Groq LLaMA 3.1 (active model)

# Whisper Configuration (for ASR - runs locally, no API key needed)
WHISPER_MODEL_SIZE = "base"  # Options: "tiny", "base", "small", "medium", "large"
# tiny = fastest, large = most accurate

# ElevenLabs Configuration
ELEVENLABS_VOICE_ID = "21m00Tcm4TlvDq8ikWAM"  # Bella voice (natural sounding)
ELEVENLABS_MODEL_ID = "eleven_turbo_v2_5"  # Updated to latest free tier model

# Audio Configuration
SAMPLE_RATE = 16000
CHANNELS = 1
CHUNK_SIZE = 4096
SILENCE_THRESHOLD = 0.02
SILENCE_DURATION = 1.5  # seconds

# Streamlit Configuration
APP_TITLE = "Real-time Voice AI Agent"
APP_DESCRIPTION = "Talk to an AI agent powered by Groq & ElevenLabs"
