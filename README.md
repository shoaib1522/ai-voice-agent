# 🎤 Real-Time Voice AI Agent

A Python application that listens to your voice, understands it using AI, and responds back with natural speech.

## Features

✅ **Speech-to-Text (ASR)** - Convert your voice to text using Local Whisper (OpenAI)
✅ **AI Understanding** - Process queries with Groq Mixtral
✅ **Text-to-Speech (TTS)** - Generate natural voice responses with ElevenLabs
✅ **Streamlit Interface** - Beautiful real-time web UI
✅ **Conversation Memory** - Maintain context across interactions

---

## Tech Stack

| Component | Service | Status |
|-----------|---------|--------|
| **ASR** | Local Whisper | ✅ FREE (Offline) |
| **LLM** | Groq Mixtral | ✅ Free Tier |
| **TTS** | ElevenLabs | ✅ Free Tier (10K chars/month) |
| **Frontend** | Streamlit | ✅ Open Source |
| **Backend** | Python | ✅ Open Source |

---

## Installation

### 1. Clone/Create Project
```bash
cd ai-voice-agent
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Get API Keys

#### Groq (LLM only)
1. Go to https://console.groq.com
2. Sign up → Create account
3. Go to **API Keys** section
4. Click **Create API Key**
5. Copy the key (format: `gsk_xxxx...`)

#### ElevenLabs (TTS)
1. Go to https://elevenlabs.io
2. Sign up → Create account
3. Go to **Settings** → **API Key**
4. Copy the key (format: `sk_xxxx...`)

**Note:** Whisper (ASR) runs locally - NO API KEY NEEDED! It will auto-download on first use.

### 5. Create `.env` File
```bash
# In project root directory
echo GROQ_API_KEY=your_groq_key > .env
echo ELEVENLABS_API_KEY=your_elevenlabs_key >> .env
```

Or manually create `.env`:
```env
GROQ_API_KEY=gsk_your_groq_api_key
ELEVENLABS_API_KEY=sk_your_elevenlabs_api_key
```

---

## Usage

### Run Streamlit App
```bash
streamlit run frontend/app.py
```

The app will open at `http://localhost:8501`

### Features in UI

1. **🎙️ Start Recording** - Record 5 seconds of audio
2. **📤 Upload Audio** - Upload existing audio files
3. **🔊 Listen to Response** - Play AI's voice response
4. **📝 Conversation History** - View all interactions
5. **⚙️ Customize AI** - Change system prompt in settings

---

## Project Structure

```
ai-voice-agent/
├── frontend/
│   ├── app.py                 # Streamlit UI
│   └── __init__.py
├── backend/
│   ├── asr_service.py         # Speech-to-Text (Groq Whisper)
│   ├── llm_service.py         # AI Agent (Groq LLaMA)
│   ├── tts_service.py         # Text-to-Speech (ElevenLabs)
│   ├── voice_agent.py         # Main orchestrator
│   └── __init__.py
├── config/
│   ├── settings.py            # Configuration & API keys
│   └── __init__.py
├── utils/
│   ├── audio.py               # Audio utilities
│   └── __init__.py
├── .env                       # API keys (not in git)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## How It Works

### Flow Diagram
```
User speaks
    ↓
Microphone captures audio
    ↓
Groq Whisper (ASR) → Transcribe to text
    ↓
Groq LLaMA (LLM) → Generate response
    ↓
ElevenLabs (TTS) → Convert to speech
    ↓
Speaker plays response
```

### Step-by-Step

1. **Recording** - Capture 5 seconds of audio from microphone
2. **ASR** - Send to Groq Whisper API → Get text transcription
3. **LLM** - Send text to Groq LLaMA → Get AI response
4. **TTS** - Send response to ElevenLabs → Get audio file
5. **Playback** - Display text and play audio to user

---

## Configuration

Edit `config/settings.py` to customize:

```python
# Groq Models
GROQ_ASR_MODEL = "whisper-large-v3-turbo"  # ASR model
GROQ_LLM_MODEL = "llama-3.1-70b-versatile"  # LLM model

# ElevenLabs
ELEVENLABS_VOICE_ID = "21m00Tcm4TlvDq8ikWAM"  # Voice selection
ELEVENLABS_MODEL_ID = "eleven_monolingual_v1"

# Audio Settings
SAMPLE_RATE = 16000  # Sampling rate
CHANNELS = 1  # Mono audio
```

---

## Troubleshooting

### "API Key not found"
- Check `.env` file exists in project root
- Verify API keys are correct
- Restart Streamlit app

### "No audio input device"
- Check microphone is connected
- Run: `python -c "import sounddevice; sounddevice.query_devices()"`
- Select correct device in settings

### "ElevenLabs rate limit exceeded"
- Free tier: 10,000 characters/month
- Shorten responses in system prompt
- Clear conversation history between tests

### Audio quality issues
- Check microphone volume
- Use quieter environment
- Try different voice ID in ElevenLabs settings

---

## Free Tier Limits

| Service | Limit | Reset |
|---------|-------|-------|
| Groq Whisper | 10,000 requests/month | Monthly |
| Groq LLaMA | 14,400 requests/day | Daily |
| ElevenLabs | 10,000 chars/month | Monthly |

---

## Example Usage

### Simple Chat
```python
from backend.voice_agent import VoiceAgent

agent = VoiceAgent()
result = agent.process_voice_input("user_audio.wav")

print(f"You said: {result['transcription']}")
print(f"AI says: {result['response']}")
```

### Custom System Prompt
```python
agent = VoiceAgent(
    system_prompt="You are a helpful customer service agent. Keep responses under 50 words."
)
```

---

## Tips & Best Practices

✅ **Keep responses short** - Shorter responses = more free API usage
✅ **Clear history regularly** - Prevents context from growing too large
✅ **Customize system prompt** - Change AI personality in settings
✅ **Monitor free tier usage** - Check API dashboards periodically
✅ **Test with pre-recorded audio** - Faster development iteration

---

## Future Enhancements

- [ ] Tool calling (integrate with APIs/functions)
- [ ] Multiple language support
- [ ] Custom voice cloning
- [ ] Conversation transcription export
- [ ] Real-time transcription display
- [ ] Voice emotion detection
- [ ] Integration with weather/news APIs

---

## License

MIT License - Feel free to use and modify

---

## Support

- **Groq Docs:** https://console.groq.com/docs
- **ElevenLabs Docs:** https://elevenlabs.io/docs
- **Streamlit Docs:** https://docs.streamlit.io

---

**Made with ❤️ for voice AI**
