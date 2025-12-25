"""
TTS (Text-to-Speech) Service
Converts text to speech using ElevenLabs API
"""

from elevenlabs.client import ElevenLabs
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from config.settings import ELEVENLABS_API_KEY, ELEVENLABS_VOICE_ID, ELEVENLABS_MODEL_ID


class TTSService:
    def __init__(self, voice_id=None):
        self.client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
        self.voice_id = voice_id or ELEVENLABS_VOICE_ID
        self.model = ELEVENLABS_MODEL_ID

    def text_to_speech(self, text, output_file="output.mp3"):
        """
        Convert text to speech and save as audio file

        Args:
            text: Text to convert to speech
            output_file: Output audio file path

        Returns:
            Path to audio file or None if error
        """
        try:
            audio = self.client.generate(
                text=text,
                voice=self.voice_id,
                model=self.model
            )

            # Save audio to file
            with open(output_file, "wb") as f:
                for chunk in audio:
                    f.write(chunk)

            return output_file

        except Exception as e:
            print(f"Error in text-to-speech: {str(e)}")
            return None

    def text_to_speech_bytes(self, text):
        """
        Convert text to speech and return as bytes

        Args:
            text: Text to convert to speech

        Returns:
            Audio bytes
        """
        try:
            audio = self.client.generate(
                text=text,
                voice=self.voice_id,
                model=self.model
            )

            # Collect all chunks into bytes
            audio_bytes = b""
            for chunk in audio:
                audio_bytes += chunk

            return audio_bytes

        except Exception as e:
            print(f"Error in text-to-speech: {str(e)}")
            return None

    def get_available_voices(self):
        """
        Get list of available voices

        Returns:
            List of voice objects
        """
        try:
            voices = self.client.voices.get_all()
            return voices
        except Exception as e:
            print(f"Error getting voices: {str(e)}")
            return None

    def set_voice(self, voice_id):
        """
        Set a different voice for TTS

        Args:
            voice_id: Voice ID from ElevenLabs
        """
        self.voice_id = voice_id


# Example usage
if __name__ == "__main__":
    tts = TTSService()
    output = tts.text_to_speech(
        "Hello! I am an AI voice agent. How can I help you today?",
        "output.mp3"
    )
    print(f"Audio saved to: {output}")
