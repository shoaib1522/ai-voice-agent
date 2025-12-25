"""
ASR (Automatic Speech Recognition) Service
Converts audio to text using local Whisper model (OpenAI)
No API key needed - runs locally!
"""

import whisper
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))


class ASRService:
    def __init__(self, model_size="base"):
        """
        Initialize ASR with local Whisper model

        Args:
            model_size: Size of model - "tiny", "base", "small", "medium", "large"
                       smaller = faster, larger = more accurate
                       "base" is a good balance
        """
        self.model_size = model_size
        self.model = None
        self._load_model_lazy()

    def _load_model_lazy(self):
        """Lazy load model on first use with error handling"""
        if self.model is None:
            try:
                print(f"Loading Whisper {self.model_size} model... (downloading on first use)")
                self.model = whisper.load_model(self.model_size)
                print(f"[OK] Model loaded successfully")
            except Exception as e:
                print(f"Error loading Whisper model: {e}")
                print("Make sure you have internet connection for first-time model download")
                raise

    def transcribe_audio(self, audio_file_path):
        """
        Transcribe audio file to text using local Whisper

        Args:
            audio_file_path: Path to audio file (WAV, MP3, etc.)

        Returns:
            Transcribed text
        """
        try:
            import os
            from pathlib import Path

            print(f"Transcribing: {audio_file_path}")

            # Convert to absolute path if relative
            audio_path = Path(audio_file_path).resolve()

            if not audio_path.exists():
                return f"Error: Audio file not found at {audio_path}"

            file_size = audio_path.stat().st_size
            print(f"File size: {file_size} bytes")

            # Use librosa to load audio (doesn't require ffmpeg)
            import librosa
            audio_data, sr = librosa.load(str(audio_path), sr=16000)

            # Transcribe using the loaded audio data
            result = self.model.transcribe(
                audio_data,
                language="en",
                fp16=False  # Disable FP16 for CPU compatibility
            )

            text = result.get("text", "").strip()
            if not text:
                return "Error: No speech detected in audio"
            return text
        except FileNotFoundError as e:
            print(f"FileNotFoundError: {str(e)}")
            return f"Error: Audio file not found at {audio_file_path}"
        except Exception as e:
            print(f"Transcription error: {str(e)}")
            import traceback
            traceback.print_exc()
            return f"Error transcribing audio: {str(e)}"

    def transcribe_from_bytes(self, audio_bytes, audio_format="wav"):
        """
        Transcribe audio from bytes

        Args:
            audio_bytes: Audio data as bytes
            audio_format: Format of audio (wav, mp3, etc.)

        Returns:
            Transcribed text
        """
        try:
            import tempfile
            # Save bytes to temporary file
            with tempfile.NamedTemporaryFile(suffix=f".{audio_format}", delete=False) as tmp:
                tmp.write(audio_bytes)
                tmp_path = tmp.name

            # Transcribe the temp file
            result = self.model.transcribe(tmp_path, language="en")

            # Clean up temp file
            Path(tmp_path).unlink()

            return result["text"]
        except Exception as e:
            return f"Error transcribing audio: {str(e)}"


# Example usage
if __name__ == "__main__":
    asr = ASRService()
    text = asr.transcribe_audio("temp_audio.wav")
    print(f"Transcribed: {text}")
