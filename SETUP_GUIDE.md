# 🎤 Voice AI Agent - Setup Guide

## Prerequisites

Before running the app, make sure you have:

1. **Python 3.8+** installed
2. **Internet Connection** (for first-time Whisper model download)
3. **Microphone** connected to your computer
4. **API Keys** from Groq and ElevenLabs

---

## Step 1: Install Dependencies

```bash
cd "d:\Spiral Lab\ai-voice-agent"
pip install -r requirements.txt
```

**Note:** This includes:
- `openai-whisper` - Local Whisper model for speech-to-text
- `groq` - For LLM responses
- `elevenlabs` - For text-to-speech
- `streamlit` - Web UI

---

## Step 2: Get API Keys

### Groq API Key
1. Go to https://console.groq.com
2. Sign up → Create account
3. Navigate to **API Keys** section
4. Click **Create API Key**
5. Copy your key (format: `gsk_xxxx...`)

### ElevenLabs API Key
1. Go to https://elevenlabs.io
2. Sign up → Create account
3. Go to **Account** → **Settings** → **API Key**
4. Copy your key (format: `sk_xxxx...`)

---

## Step 3: Configure `.env` File

Edit `.env` in your project root:

```env
GROQ_API_KEY=your_groq_key_here
ELEVENLABS_API_KEY=your_elevenlabs_key_here
```

**Example:**
```env
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxx
ELEVENLABS_API_KEY=sk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

**Note**: Replace with your actual API keys from:
- Groq: https://console.groq.com/keys
- ElevenLabs: https://elevenlabs.io/app/speech-synthesis

---

## Step 4: First Run (Download Whisper Model)

⚠️ **IMPORTANT:** First run requires internet to download Whisper model!

### Run once to download model:
```bash
streamlit run frontend/app.py
```

**What happens:**
1. App starts and shows "Initializing Voice AI Agent..."
2. Whisper model (~2.7GB for "base") downloads automatically
3. This takes 5-10 minutes depending on internet speed
4. Once downloaded, it's cached locally - future runs are instant!

### Monitor download:
- Watch the terminal for download progress
- DO NOT close the app during download
- Keep internet connection active

---

## Step 5: Use the App

Once the model is downloaded:

```bash
streamlit run frontend/app.py
```

The app opens at: **http://localhost:8501**

---

## Troubleshooting

### "getaddrinfo failed" Error
**Problem:** No internet connection when starting for first time
**Solution:**
- Check your internet connection
- Restart the app with internet enabled
- The model will download automatically

### "URLError" When Loading Whisper
**Problem:** Network timeout during download
**Solution:**
- Try again with better internet connection
- Use a wired connection instead of WiFi
- Check if firewall is blocking downloads

### App Takes Long Time to Start
**Problem:** First time loading Whisper model
**Solution:**
- This is normal! Model downloads on first use
- Can take 5-15 minutes depending on internet
- You'll see "Initializing..." message
- Wait patiently, don't close the app

### Model Not Loading After Download
**Problem:** Model files corrupted
**Solution:**
- Delete cached model: `%APPDATA%\OpenAI\Whisper`
- Or: `C:\Users\{YourUsername}\AppData\Roaming\OpenAI\Whisper`
- Restart app to re-download

### "No module named" Errors
**Problem:** Dependencies not installed
**Solution:**
```bash
pip install -r requirements.txt --upgrade
```

---

## Model Size Options

The Whisper model size can be changed in `config/settings.py`:

```python
WHISPER_MODEL_SIZE = "base"  # Change this value
```

**Options:**
- `"tiny"` - 387MB, fastest, less accurate
- `"base"` - 1.4GB, good balance (default)
- `"small"` - 461MB, good accuracy
- `"medium"` - 1.5GB, better accuracy
- `"large"` - 2.9GB, best accuracy, slowest

**Default is "base"** - good balance of speed and accuracy.

---

## Offline Usage

After first download:
- ✅ Whisper model works **offline** - no internet needed
- ⚠️ Groq API requires internet (for LLM)
- ⚠️ ElevenLabs requires internet (for TTS)

---

## FAQ

**Q: Do I need all 3 API keys?**
A:
- ✅ Groq (required for AI responses)
- ✅ ElevenLabs (required for voice output)
- ❌ OpenAI (NOT needed - we use local Whisper)

**Q: How much disk space needed?**
A: ~3-4GB total:
- Whisper model: 1.4GB (base size)
- Other dependencies: 1-2GB
- Room for future models: 1GB

**Q: Can I use a smaller/larger model?**
A: Yes! Edit `config/settings.py`:
```python
WHISPER_MODEL_SIZE = "tiny"  # Use tiny for speed
```

**Q: Is Whisper accurate?**
A: Yes, very good!
- "base" model: ~95% accuracy for clear speech
- "large" model: ~98% accuracy

**Q: Can I run this on GPU?**
A: Yes! Install `torch` with GPU support for faster transcription.

---

## Next Steps

1. ✅ Install dependencies
2. ✅ Get API keys
3. ✅ Configure `.env`
4. ✅ Run app for first time (download Whisper)
5. ✅ Record audio and test

**Questions?** Check the README.md or error messages in terminal.

---

Made with ❤️ for Voice AI
