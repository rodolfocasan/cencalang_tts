# cencalang_tts/__init__.py
from .tts_generator import TTSGenerator
from .voice_manager import VoiceManager

from .config import (
    DEFAULT_VOICE_CONFIG,
    FALLBACK_VOICES,
    MAX_TEXT_LENGTH,
    MIN_TEXT_LENGTH,
    MAX_BATCH_SIZE,
    DEFAULT_SPEED,
    DEFAULT_VOLUME,
    DEFAULT_PITCH,
    OUTPUT_FORMAT,
    DEFAULT_OUTPUT_DIR,
    DEFAULT_PREFIX,
    SPEED_RANGE,
    VOLUME_RANGE,
    PITCH_RANGE
)





__version__ = "1.0.0"
__all__ = [
    "TTSGenerator",
    "VoiceManager",
    
    "DEFAULT_VOICE_CONFIG",
    "FALLBACK_VOICES",
    "MAX_TEXT_LENGTH",
    "MIN_TEXT_LENGTH",
    "MAX_BATCH_SIZE",
    "DEFAULT_SPEED",
    "DEFAULT_VOLUME",
    "DEFAULT_PITCH",
    "OUTPUT_FORMAT",
    "DEFAULT_OUTPUT_DIR",
    "DEFAULT_PREFIX",
    "SPEED_RANGE",
    "VOLUME_RANGE",
    "PITCH_RANGE"
]