"""
Text-to-Speech Service
Converts text responses to speech with female voice
"""

import os
import pyttsx3
import tempfile
from typing import Optional

# Global TTS engine
_TTS_ENGINE = None


def get_tts_engine():
    """Initialize and return TTS engine with female voice."""
    global _TTS_ENGINE
    
    if _TTS_ENGINE is not None:
        return _TTS_ENGINE
    
    try:
        engine = pyttsx3.init()
        
        # Try to set a female voice
        voices = engine.getProperty('voices')
        female_voice = None
        
        # Look for female voices (common names/IDs)
        for voice in voices:
            voice_name = voice.name.lower()
            voice_id = voice.id.lower()
            
            # Check for female indicators in voice name/ID
            if any(indicator in voice_name or indicator in voice_id 
                   for indicator in ['female', 'zira', 'hazel', 'susan', 'karen', 'samantha', 'victoria']):
                female_voice = voice.id
                break
        
        # If no specific female voice found, use second voice (often female on Windows)
        if not female_voice and len(voices) > 1:
            female_voice = voices[1].id
        
        if female_voice:
            engine.setProperty('voice', female_voice)
            print(f"✅ TTS Female Voice: {voice.name if 'voice' in locals() else 'Default'}")
        
        # Set speech rate and volume
        engine.setProperty('rate', 150)  # Speed (words per minute)
        engine.setProperty('volume', 0.9)  # Volume (0.0 to 1.0)
        
        _TTS_ENGINE = engine
        return engine
    
    except Exception as e:
        print(f"Warning: TTS initialization failed: {e}")
        return None


def text_to_speech(text: str, save_to_file: Optional[str] = None) -> Optional[str]:
    """
    Convert text to speech.
    
    Args:
        text: Text to convert to speech
        save_to_file: Optional path to save audio file
        
    Returns:
        Path to saved audio file, or None if failed
    """
    engine = get_tts_engine()
    
    if not engine:
        return None
    
    try:
        if save_to_file:
            engine.save_to_file(text, save_to_file)
            engine.runAndWait()
            return save_to_file
        else:
            # Save to temporary file
            temp_dir = tempfile.gettempdir()
            temp_file = os.path.join(temp_dir, f"tts_{os.getpid()}.wav")
            engine.save_to_file(text, temp_file)
            engine.runAndWait()
            return temp_file
    
    except Exception as e:
        print(f"Error in text_to_speech: {e}")
        return None


def speak(text: str):
    """
    Speak text directly (for server-side use).
    
    Args:
        text: Text to speak
    """
    engine = get_tts_engine()
    
    if not engine:
        print(f"TTS not available. Text: {text}")
        return
    
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"Error speaking text: {e}")


