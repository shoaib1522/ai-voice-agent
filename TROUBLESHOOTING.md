# Troubleshooting Guide

## Common Issues and Solutions

### 1. Audio File Not Found Error

**Problem**: 
```
Error: Audio file not found at D:\path\to\audio\file.wav
```

**Cause**: FFmpeg dependency was missing (now fixed with librosa)

**Solution**: Already fixed in codebase
- The application now uses librosa for audio loading
- No FFmpeg installation needed
- Update to latest version if experiencing this issue

### 2. Whisper Model Download Fails

**Problem**:
```
URLError: <urlopen error [Errno 11002] getaddrinfo failed>
```

**Cause**: No internet connection when Whisper tries to download the model

**Solution**:
1. Ensure you have an active internet connection
2. First run requires downloading ~2.7GB model
3. Subsequent runs use cached model
4. Check your firewall/proxy settings

### 3. API Key Errors

**Problem**:
```
Authentication failed: Invalid API key
```

**Solution**:
1. Verify API keys in `.env` file:
   ```bash
   cat .env
   ```
2. Check for typos or extra spaces
3. Regenerate API keys from:
   - Groq: https://console.groq.com
   - ElevenLabs: https://elevenlabs.io/app/speech-synthesis

### 4. Quiet Audio Not Detected

**Problem**: 
```
Error: No speech detected in audio
```

**Cause**: Microphone input is too quiet

**Solution**:
1. Speak louder during recording
2. Move microphone closer
3. Check microphone volume in system settings
4. Try a different microphone

### 5. Unicode Encoding Error on Windows

**Problem**:
```
UnicodeEncodeError: 'charmap' codec can't encode character
```

**Cause**: Windows console can't display Unicode emoji characters

**Solution**: Already fixed in codebase
- Replaced emoji with ASCII characters
- Use UTF-8 encoding in console

### 6. Port Already in Use

**Problem**:
```
Address already in use: 0.0.0.0:8501
```

**Cause**: Streamlit port 8501 is already occupied

**Solution**:
```bash
# Run on different port
streamlit run frontend/app.py --server.port 8502
```

### 7. Out of Memory Error

**Problem**:
```
MemoryError: Unable to allocate memory
```

**Cause**: Whisper model is too large for available RAM

**Solution**:
1. Use smaller model: Change "base" to "tiny" in config/settings.py
2. Close other applications
3. Increase available system memory
4. Note: "tiny" has lower accuracy but lower memory usage

### 8. ModuleNotFoundError

**Problem**:
```
ModuleNotFoundError: No module named 'librosa'
```

**Cause**: Dependencies not installed

**Solution**:
```bash
pip install -r requirements.txt
```

### 9. Streamlit Cache Issues

**Problem**: Changes don't reflect in running app

**Solution**:
```bash
# Clear Streamlit cache
streamlit cache clear

# Restart the app
streamlit run frontend/app.py
```

### 10. CUDA/GPU Issues

**Problem**: GPU not detected or CUDA errors

**Solution**:
- Current setup optimized for CPU (fp16=False)
- If you have GPU:
  1. Install CUDA toolkit
  2. Install torch with GPU support
  3. Change fp16=True in asr_service.py

## Performance Optimization Tips

### Reduce Latency
1. Use "tiny" Whisper model (faster but less accurate)
2. Reduce audio recording length
3. Use faster Groq models if available

### Reduce Memory Usage
1. Use smaller Whisper model
2. Clear conversation history periodically
3. Limit audio file sizes

### Improve Transcription Accuracy
1. Speak clearly and slowly
2. Reduce background noise
3. Use "small" or "medium" Whisper models
4. Increase recording duration (more context)

## Debug Mode

Enable verbose logging:
```bash
# In asr_service.py, uncomment debug prints
print(f"[DEBUG] Processing: {audio_path}")
print(f"[DEBUG] Audio shape: {audio_data.shape}")
```

## Getting Help

If issues persist:
1. Check logs in console output
2. Review traceback messages
3. Verify all dependencies are installed
4. Check API key validity
5. Ensure internet connection for first-time setup

## Performance Metrics

Expected performance on typical system:
- Audio Recording: < 100ms setup
- Whisper Loading: 10-20 seconds (first time only)
- Transcription (5s audio): 5-15 seconds
- LLM Response Generation: 2-10 seconds
- TTS Synthesis: 2-5 seconds
- **Total Time**: 15-40 seconds per interaction

