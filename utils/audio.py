import sounddevice as sd
import numpy as np
from scipy.io import wavfile
import os
from config.settings import SAMPLE_RATE, CHANNELS, CHUNK_SIZE, SILENCE_THRESHOLD, SILENCE_DURATION


def record_audio(duration=10, callback=None):
    """
    Record audio from microphone

    Args:
        duration: Maximum recording duration in seconds
        callback: Optional callback function called on each chunk

    Returns:
        numpy array of audio data
    """
    print(f"Recording for up to {duration} seconds... (Press Ctrl+C to stop)")

    try:
        audio_data = sd.rec(
            int(duration * SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=CHANNELS,
            dtype='float32',
            blocksize=CHUNK_SIZE
        )
        sd.wait()  # Wait until recording is finished

        return audio_data.flatten()

    except KeyboardInterrupt:
        print("Recording stopped by user")
        return None
    except Exception as e:
        print(f"Error recording audio: {e}")
        return None


def save_audio(audio_data, filename="temp_audio.wav"):
    """
    Save audio data to WAV file

    Args:
        audio_data: numpy array of audio
        filename: output filename

    Returns:
        Path to saved file
    """
    try:
        # Normalize audio to 16-bit range
        audio_data = np.int16(audio_data / np.max(np.abs(audio_data)) * 32767)

        wavfile.write(filename, SAMPLE_RATE, audio_data)
        return filename
    except Exception as e:
        print(f"Error saving audio: {e}")
        return None


def load_audio(filename):
    """
    Load audio from WAV file

    Args:
        filename: path to audio file

    Returns:
        tuple of (sample_rate, audio_data)
    """
    try:
        sample_rate, audio_data = wavfile.read(filename)
        return sample_rate, audio_data
    except Exception as e:
        print(f"Error loading audio: {e}")
        return None, None


def play_audio(audio_data=None, filename=None):
    """
    Play audio either from numpy array or file

    Args:
        audio_data: numpy array or filename to play
        filename: optional path to audio file
    """
    try:
        if filename:
            sample_rate, audio_data = load_audio(filename)
            if audio_data is None:
                return

        # Normalize if needed
        if np.max(np.abs(audio_data)) > 1:
            audio_data = audio_data / np.max(np.abs(audio_data))

        sd.play(audio_data, SAMPLE_RATE)
        sd.wait()
        print("Playback finished")

    except Exception as e:
        print(f"Error playing audio: {e}")


def get_available_devices():
    """
    Get list of available audio devices

    Returns:
        List of device names
    """
    try:
        devices = sd.query_devices()
        return devices
    except Exception as e:
        print(f"Error querying devices: {e}")
        return None
