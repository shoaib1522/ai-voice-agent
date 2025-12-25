# Voice AI Agent - Architecture Documentation

## Overview
The Voice AI Agent is a modular, service-oriented architecture designed for real-time voice conversation with AI.

## Architecture Diagram

```
User Input (Voice)
       ↓
┌──────────────────────────────────────┐
│   Streamlit Web Interface            │
│   (frontend/app.py)                  │
│   - Audio Recording                  │
│   - File Upload                      │
│   - Response Display                 │
└──────────────────────────────────────┘
       ↓
┌──────────────────────────────────────┐
│   Voice Agent Orchestrator           │
│   (backend/voice_agent.py)           │
│   - Pipeline Coordination            │
│   - Error Handling                   │
└──────────────────────────────────────┘
       ↓
   ┌───┴───┬──────────┬──────────┐
   ↓       ↓          ↓          ↓
┌─────┐ ┌──────┐ ┌──────────┐ ┌────────┐
│ ASR │ │ LLM  │ │   TTS    │ │ Config │
│ (1) │ │ (2)  │ │   (3)    │ │ (Cfg)  │
└─────┘ └──────┘ └──────────┘ └────────┘
   ↓       ↓          ↓
 Text    Response   Speech
```

## Core Components

### 1. Frontend Layer
- **File**: `frontend/app.py`
- **Framework**: Streamlit
- **Responsibilities**:
  - User interface for recording/uploading audio
  - Display transcriptions and AI responses
  - Audio playback functionality
  - Conversation history management

### 2. Orchestration Layer
- **File**: `backend/voice_agent.py`
- **Class**: `VoiceAgent`
- **Responsibilities**:
  - Coordinate ASR → LLM → TTS pipeline
  - Manage error flow
  - Persist audio files
  - System prompt management

### 3. Service Layer

#### ASR Service (Speech-to-Text)
- **File**: `backend/asr_service.py`
- **Model**: OpenAI Whisper (local, no API needed)
- **Key Fix**: Uses librosa for audio loading (avoids FFmpeg dependency)
- **Sample Rate**: 16kHz
- **Language**: English

#### LLM Service (AI Response)
- **File**: `backend/llm_service.py`
- **API**: Groq (fast inference)
- **Model**: llama-3.1-8b-instant
- **Features**:
  - Conversation history
  - Custom system prompts
  - Context-aware responses

#### TTS Service (Text-to-Speech)
- **File**: `backend/tts_service.py`
- **API**: ElevenLabs
- **Model**: eleven_turbo_v2_5
- **Output Format**: MP3
- **Voice**: Natural-sounding (Bella)

### 4. Configuration Layer
- **File**: `config/settings.py`
- **Purpose**: Centralized configuration management
- **Contains**:
  - Model names and versions
  - API settings
  - Audio parameters
  - Voice configurations

### 5. Utilities
- **File**: `utils/audio.py`
- **Functions**:
  - `record_audio()`: Microphone input
  - `save_audio()`: WAV file persistence
  - `play_audio()`: Audio playback

## Data Flow

```
1. User speaks into microphone
   ↓
2. Streamlit records audio (5 seconds)
   ↓
3. Save to: audio_files/user_audio.wav
   ↓
4. VoiceAgent.process_voice_input()
   ├─ ASR: Convert speech → text
   │  └─ Uses librosa to load audio file
   │  └─ Whisper transcribes to text
   ├─ LLM: Generate response
   │  └─ Send transcribed text to Groq
   │  └─ Get AI response
   └─ TTS: Convert response → speech
      └─ Send text to ElevenLabs
      └─ Save as audio_files/response.mp3
   ↓
5. Streamlit displays transcription and response
   ↓
6. User hears AI response through audio player
```

## Key Design Decisions

### 1. Local Whisper Instead of API
- **Why**: No API key needed, privacy, offline capable
- **Trade-off**: Larger initial download (~2.7GB)

### 2. Groq Instead of OpenAI
- **Why**: Fast inference, free tier available
- **Benefit**: Lower latency for voice conversations

### 3. ElevenLabs for TTS
- **Why**: Natural-sounding voice, good free tier
- **Alternative Considered**: Google Cloud TTS (rejected per requirements)

### 4. Librosa for Audio Loading
- **Why**: Avoids FFmpeg dependency
- **Problem Solved**: Audio transcription failing on Windows
- **Benefit**: Better cross-platform compatibility

### 5. Modular Service Architecture
- **Why**: Separation of concerns
- **Benefit**: Easy to swap services or add features

## Error Handling

```
Error Scenarios:
├─ Audio File Not Found
│  └─ Checked in ASRService before processing
├─ Transcription Failed
│  └─ Detected in VoiceAgent, returns error message
├─ LLM Error
│  └─ Caught and logged with graceful fallback
└─ TTS Error
   └─ User notified, conversation continues
```

## Performance Considerations

- **Audio Recording**: 5 seconds max (balanced for quick responses)
- **Whisper Model**: "base" size (good accuracy/speed balance)
- **Sample Rate**: 16kHz (Whisper standard)
- **Streaming**: Async operations where possible

## Security

- API keys stored in `.env` file (not in git)
- `.gitignore` prevents accidental credential leaks
- Audio files persisted locally (user privacy)
- No data sent to external services except APIs

## Future Enhancements

1. Real-time streaming transcription
2. Multiple language support
3. Custom voice selection
4. Persistent conversation history database
5. Performance monitoring and logging
6. Multi-user support with authentication
