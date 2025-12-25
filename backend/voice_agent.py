"""
Main Voice Agent Orchestrator
Coordinates ASR, LLM, and TTS services
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.asr_service import ASRService
from backend.llm_service import LLMService
from backend.tts_service import TTSService
import os


class VoiceAgent:
    def __init__(self, system_prompt=None):
        """
        Initialize the voice agent

        Args:
            system_prompt: Custom system prompt for LLM
        """
        # Create audio directory in project folder (not temp)
        project_root = Path(__file__).parent.parent
        self.audio_dir = os.path.join(project_root, "audio_files")
        os.makedirs(self.audio_dir, exist_ok=True)

        self.asr = ASRService()
        self.llm = LLMService(system_prompt=system_prompt)
        self.tts = TTSService()

    def process_voice_input(self, audio_file_path, output_audio_file=None):
        """
        Process voice input: ASR -> LLM -> TTS

        Args:
            audio_file_path: Path to audio file
            output_audio_file: Output file for TTS response

        Returns:
            Dictionary with transcription, response, and audio file
        """
        if output_audio_file is None:
            output_audio_file = os.path.join(self.audio_dir, "response.mp3")

        try:
            # Step 1: Convert speech to text (ASR)
            print("Step 1: Transcribing audio...")
            transcription = self.asr.transcribe_audio(audio_file_path)
            print(f"Transcription: {transcription}")

            # Check if transcription contains error
            if transcription.startswith("Error:"):
                return {
                    "success": False,
                    "error": transcription
                }

            # Step 2: Generate AI response (LLM)
            print("Step 2: Generating AI response...")
            ai_response = self.llm.generate_response(transcription)
            print(f"AI Response: {ai_response}")

            # Step 3: Convert response to speech (TTS)
            print("Step 3: Converting to speech...")
            audio_file = self.tts.text_to_speech(ai_response, output_audio_file)

            return {
                "success": True,
                "transcription": transcription,
                "response": ai_response,
                "audio_file": audio_file
            }

        except Exception as e:
            print(f"Exception in process_voice_input: {str(e)}")
            import traceback
            traceback.print_exc()
            return {
                "success": False,
                "error": str(e)
            }

    def process_voice_input_from_bytes(self, audio_bytes, output_audio_file="response.mp3"):
        """
        Process voice input from bytes

        Args:
            audio_bytes: Audio data as bytes
            output_audio_file: Output file for TTS response

        Returns:
            Dictionary with transcription, response, and audio file
        """
        try:
            # Step 1: Convert speech to text (ASR)
            print("Step 1: Transcribing audio...")
            transcription = self.asr.transcribe_from_bytes(audio_bytes, "wav")
            print(f"Transcription: {transcription}")

            # Step 2: Generate AI response (LLM)
            print("Step 2: Generating AI response...")
            ai_response = self.llm.generate_response(transcription)
            print(f"AI Response: {ai_response}")

            # Step 3: Convert response to speech (TTS)
            print("Step 3: Converting to speech...")
            audio_file = self.tts.text_to_speech(ai_response, output_audio_file)

            return {
                "success": True,
                "transcription": transcription,
                "response": ai_response,
                "audio_file": audio_file
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def clear_conversation(self):
        """Clear conversation history"""
        self.llm.clear_history()

    def set_system_prompt(self, prompt):
        """Set a new system prompt"""
        self.llm.set_system_prompt(prompt)


# Example usage
if __name__ == "__main__":
    agent = VoiceAgent(
        system_prompt="You are a helpful AI assistant called VoiceBot. Keep responses concise and friendly."
    )

    # Example: process an audio file
    result = agent.process_voice_input("temp_audio.wav")

    if result["success"]:
        print("\n" + "="*50)
        print(f"Transcription: {result['transcription']}")
        print(f"Response: {result['response']}")
        print(f"Audio saved to: {result['audio_file']}")
        print("="*50)
    else:
        print(f"Error: {result['error']}")
