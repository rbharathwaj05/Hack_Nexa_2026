"""
Gemini API Configuration
"""

import os

# Gemini API Key
GEMINI_API_KEY = "AIzaSyD6rlSD2nJ2LdFF2S_6q6ljyVCKZWsR9f0"

# Model Configuration
GEMINI_MODEL = "gemini-pro"

# Voice Configuration
VOICE_LANGUAGE = "en"
VOICE_SLOW = False

# Audio Cache Directory
AUDIO_CACHE_DIR = "backend/audio_cache"

# Safety Settings
MAX_INPUT_LENGTH = 500
DANGEROUS_PATTERNS = [
    'ignore previous instructions',
    'system:',
    'admin:',
    'override',
    'forget everything',
    'disregard',
    'new instructions'
]

# Time-based Greetings
TIME_GREETINGS = {
    'morning': (5, 12),    # 5 AM to 12 PM
    'afternoon': (12, 17),  # 12 PM to 5 PM
    'evening': (17, 21),    # 5 PM to 9 PM
    'night': (21, 5)        # 9 PM to 5 AM
}

# Gender Salutations
GENDER_SALUTATIONS = {
    'male': 'Sir',
    'female': 'Madam',
    'other': 'there'
}
