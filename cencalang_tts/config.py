# config.py





# Configuración de voces por defecto por idioma/región
DEFAULT_VOICE_CONFIG = {
    'es-MX': 'es-MX-JorgeNeural',      # Voz masculina mexicana
    'es-ES': 'es-ES-AlvaroNeural',      # Voz masculina española
    'es-AR': 'es-AR-TomasNeural',       # Voz masculina argentina
    'es-CO': 'es-CO-GonzaloNeural',     # Voz masculina colombiana
    'en-US': 'en-US-GuyNeural',         # Voz masculina estadounidense
    'en-GB': 'en-GB-RyanNeural',        # Voz masculina británica
    'fr-FR': 'fr-FR-HenriNeural',       # Voz masculina francesa
    'de-DE': 'de-DE-ConradNeural',      # Voz masculina alemana
}

# Límites y configuraciones de seguridad
MAX_TEXT_LENGTH = 5000          # Caracteres máximos por solicitud
MIN_TEXT_LENGTH = 1             # Mínimo de caracteres
MAX_BATCH_SIZE = 100            # Máximo de archivos en batch

# Configuraciones de audio por defecto
DEFAULT_SPEED = 1.0             # Velocidad normal (0.5 = lento, 2.0 = rápido)
DEFAULT_VOLUME = 1.0            # Volumen normal
DEFAULT_PITCH = 0               # Tono normal (Hz)

# Formato de salida
OUTPUT_FORMAT = 'audio-24khz-48kbitrate-mono-mp3'

# Voces fallback en caso de error (en orden de prioridad)
FALLBACK_VOICES = [
    'es-MX-JorgeNeural',
    'es-ES-AlvaroNeural',
    'en-US-GuyNeural'
]

# Configuración de directorios
DEFAULT_OUTPUT_DIR = 'output'
DEFAULT_PREFIX = 'audio'

# Rangos válidos para parámetros de voz
SPEED_RANGE = (-50, 100)        # Porcentaje (-50% a +100%)
VOLUME_RANGE = (-50, 50)        # Porcentaje (-50% a +50%)
PITCH_RANGE = (-50, 50)         # Hertz (-50Hz a +50Hz)