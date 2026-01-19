# Cencalang TTS
Librería de text-to-speech con streaming y guardado local opcional.





## Instalación
```bash
pip install --upgrade git+https://github.com/rodolfocasan/cencalang_tts.git
```





## Uso
### Streaming de Audio (Por defecto)
```python
import asyncio
from cencalang_tts import TTSGenerator

async def main():
    tts = TTSGenerator()
    
    # Streaming básico
    async for chunk in tts.stream("Hola mundo", voice="es-MX-JorgeNeural"):
        # Procesar chunk de audio (bytes)
        # Por ejemplo: enviar a un socket, reproducir en tiempo real, etc.
        print(f"Recibido chunk de {len(chunk)} bytes")
    
    # Streaming con fallback automático
    async for chunk in tts.stream_with_fallback(
        "Hola mundo", 
        preferred_voice="es-MX-JorgeNeural"
    ):
        # Procesar chunk
        pass

asyncio.run(main())
```

### Guardado Local (Opcional)
```python
import asyncio
from cencalang_tts import TTSGenerator

async def main():
    tts = TTSGenerator()
    
    # Guardar archivo
    await tts.save(
        text="Hola mundo",
        voice="es-MX-JorgeNeural",
        output_file="output/audio.mp3"
    )
    
    # Guardar con fallback automático
    await tts.save_with_fallback(
        text="Hola mundo",
        preferred_voice="es-MX-JorgeNeural",
        output_file="output/audio.mp3"
    )
    
    # Generación batch
    texts = ["Texto 1", "Texto 2", "Texto 3"]
    files = await tts.batch_save(
        texts=texts,
        voice="es-MX-JorgeNeural",
        output_dir="output",
        prefix="audio"
    )

asyncio.run(main())
```

### Personalización de Voz
```python
import asyncio
from cencalang_tts import TTSGenerator

async def main():
    tts = TTSGenerator()
    
    # Streaming con parámetros personalizados
    async for chunk in tts.stream(
        text="Hola mundo",
        voice="es-MX-JorgeNeural",
        rate="+20%",      # Más rápido
        volume="+10%",    # Más alto
        pitch="+5Hz"      # Tono más alto
    ):
        # Procesar chunk
        pass

asyncio.run(main())
```

### Gestión de Voces
```python
import asyncio
from cencalang_tts import VoiceManager

async def main():
    vm = VoiceManager()
    
    # Listar idiomas soportados
    languages = await vm.get_supported_languages()
    print(languages)
    
    # Obtener voces por idioma
    spanish_voices = await vm.get_voices_by_language("es")
    
    # Obtener solo voces masculinas
    male_voices = await vm.get_male_voices("es")
    
    # Buscar voces
    results = await vm.search_voices("Jorge")
    
    # Validar una voz
    is_valid = await vm.validate_voice("es-MX-JorgeNeural")
    
    # Imprimir resumen
    await vm.print_voice_summary()

asyncio.run(main())
```

## Configuración
La librería incluye configuraciones predefinidas que pueden ser importadas:

```python
from cencalang_tts import (
    DEFAULT_VOICE_CONFIG,
    FALLBACK_VOICES,
    MAX_TEXT_LENGTH,
    SPEED_RANGE,
    VOLUME_RANGE,
    PITCH_RANGE
)
```





## Características
- Streaming de audio por defecto para transmisión en tiempo real
- Guardado local opcional
- Sistema de fallback automático de voces
- Soporte para múltiples idiomas y voces
- Personalización de velocidad, volumen y tono
- Generación batch de archivos
- Validación de parámetros
- Gestión avanzada de voces