"""
Voice Service
Converts text to speech with female voice using gTTS
"""

from gtts import gTTS
import os
import logging
import hashlib
from typing import Optional

logger = logging.getLogger(__name__)

class VoiceService:
    def __init__(self, output_dir: str = "backend/audio_cache"):
        """Initialize voice service"""
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        logger.info(f"Voice service initialized. Output: {output_dir}")
    
    def text_to_speech(
        self,
        text: str,
        filename: Optional[str] = None,
        lang: str = 'en',
        slow: bool = False,
        tld: str = 'co.in'  # Indian English accent
    ) -> str:
        """Convert text to speech and return file path"""
        
        if not text or not isinstance(text, str):
            raise ValueError("Text must be a non-empty string")
        
        if not filename:
            # Generate unique filename based on text hash
            text_hash = hashlib.md5(text.encode()).hexdigest()
            filename = f"voice_{text_hash}.mp3"
        
        output_path = os.path.join(self.output_dir, filename)
        
        # Check if already cached
        if os.path.exists(output_path):
            logger.info(f"Using cached audio: {filename}")
            return output_path
        
        try:
            # Generate speech with Indian English accent (female voice by default)
            tts = gTTS(text=text, lang=lang, slow=slow, tld=tld)
            tts.save(output_path)
            
            logger.info(f"Generated audio: {filename} ({len(text)} chars)")
            return output_path
            
        except Exception as e:
            error_msg = str(e).lower()
            
            # Check for network-related errors
            if any(keyword in error_msg for keyword in ['connection', 'network', 'timeout', 'unreachable']):
                logger.error(f"Network error in TTS: {str(e)}")
                raise ConnectionError(
                    "Voice service requires internet connection. "
                    "Please check your network and try again."
                )
            
            # Check for API/service errors
            elif any(keyword in error_msg for keyword in ['403', '429', 'quota', 'limit']):
                logger.error(f"API limit error in TTS: {str(e)}")
                raise RuntimeError(
                    "Voice service temporarily unavailable. "
                    "Please try again in a few moments."
                )
            
            # Generic error
            else:
                logger.error(f"TTS error: {str(e)}")
                raise RuntimeError(f"Failed to generate voice: {str(e)}")
    
    def cleanup_old_files(self, max_age_hours: int = 24):
        """Remove old cached audio files"""
        import time
        
        current_time = time.time()
        max_age_seconds = max_age_hours * 3600
        removed_count = 0
        
        try:
            for filename in os.listdir(self.output_dir):
                file_path = os.path.join(self.output_dir, filename)
                
                if os.path.isfile(file_path):
                    file_age = current_time - os.path.getmtime(file_path)
                    
                    if file_age > max_age_seconds:
                        os.remove(file_path)
                        removed_count += 1
                        logger.info(f"Removed old audio: {filename}")
            
            if removed_count > 0:
                logger.info(f"Cleanup complete: {removed_count} files removed")
                
        except Exception as e:
            logger.error(f"Cleanup error: {str(e)}")
    
    def get_file_size(self, filepath: str) -> int:
        """Get file size in bytes"""
        try:
            return os.path.getsize(filepath)
        except:
            return 0
    
    def list_cached_files(self) -> list:
        """List all cached audio files"""
        try:
            files = []
            for filename in os.listdir(self.output_dir):
                file_path = os.path.join(self.output_dir, filename)
                if os.path.isfile(file_path):
                    files.append({
                        'filename': filename,
                        'path': file_path,
                        'size': os.path.getsize(file_path),
                        'created': os.path.getctime(file_path)
                    })
            return files
        except Exception as e:
            logger.error(f"List files error: {str(e)}")
            return []
