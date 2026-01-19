# tts_generator.py
import edge_tts
from pathlib import Path
from typing import List, Optional, AsyncIterator

from .voice_manager import VoiceManager
from .config import (
    MAX_TEXT_LENGTH, MIN_TEXT_LENGTH, MAX_BATCH_SIZE,
    DEFAULT_OUTPUT_DIR, DEFAULT_PREFIX, FALLBACK_VOICES,
    SPEED_RANGE, VOLUME_RANGE, PITCH_RANGE
)





class TTSGenerator:
    def __init__(self):
        self.voice_manager = VoiceManager()
    
    # Valida y limpia el texto de entrada
    def _validate_text(self, text: str) -> str:
        if not text or not text.strip():
            raise ValueError("[!!] El texto no puede estar vacío")
        
        text = text.strip()
        
        if len(text) < MIN_TEXT_LENGTH:
            raise ValueError(f"[!!] El texto debe tener al menos {MIN_TEXT_LENGTH} caracteres")
        
        if len(text) > MAX_TEXT_LENGTH:
            print(f"[!!] Texto truncado de {len(text)} a {MAX_TEXT_LENGTH} caracteres")
            text = text[:MAX_TEXT_LENGTH]
        return text
    
    # Valida los parámetros de voz
    def _validate_parameters(self, rate: str, volume: str, pitch: str):
        try:
            rate_val = int(rate.replace('%', '').replace('+', ''))
            if not (SPEED_RANGE[0] <= rate_val <= SPEED_RANGE[1]):
                print(f"[!!] Velocidad fuera de rango {SPEED_RANGE}, ajustando...")
        except:
            pass
        
        try:
            volume_val = int(volume.replace('%', '').replace('+', ''))
            if not (VOLUME_RANGE[0] <= volume_val <= VOLUME_RANGE[1]):
                print(f"[!!] Volumen fuera de rango {VOLUME_RANGE}, ajustando...")
        except:
            pass
        
        try:
            pitch_val = int(pitch.replace('Hz', '').replace('+', ''))
            if not (PITCH_RANGE[0] <= pitch_val <= PITCH_RANGE[1]):
                print(f"[!!] Tono fuera de rango {PITCH_RANGE}, ajustando...")
        except:
            pass
    
    # Genera audio en streaming (retorna un async generator con chunks de audio)
    async def stream(self, text: str, voice: str, rate: str = "+0%", volume: str = "+0%", pitch: str = "+0Hz") -> AsyncIterator[bytes]:
        try:
            text = self._validate_text(text)
            self._validate_parameters(rate, volume, pitch)
            
            voice_info = await self.voice_manager.get_voice_info(voice)
            if not voice_info:
                print(f"[!!] Voz '{voice}' no encontrada, usando fallback")
                voice = self.voice_manager.get_fallback_voice()
            
            communicate = edge_tts.Communicate(
                text = text,
                voice = voice,
                rate = rate,
                volume = volume,
                pitch = pitch
            )
            
            async for chunk in communicate.stream():
                if chunk["type"] == "audio":
                    yield chunk["data"]
        except ValueError as e:
            print(f"[!!] Error de validación: {e}")
            raise
        except Exception as e:
            print(f"[!!] Error en streaming de audio: {e}")
            raise
    
    # Genera audio con streaming y sistema de fallback automático
    async def stream_with_fallback(self, text: str, preferred_voice: str, rate: str = "+0%", volume: str = "+0%", pitch: str = "+0Hz") -> AsyncIterator[bytes]:
        print(f"[...] Intentando streaming con voz preferida: {preferred_voice}")
        
        try:
            async for chunk in self.stream(text, preferred_voice, rate, volume, pitch):
                yield chunk
            return
        except Exception as e:
            print(f"[!!] Error con voz preferida: {e}")
        
        # Intentar con fallbacks
        print("[...] Intentando con voces fallback...")
        for i, fallback in enumerate(FALLBACK_VOICES):
            if fallback == preferred_voice:
                continue
            
            print(f" - Intento {i+1}/{len(FALLBACK_VOICES)}: {fallback}")
            try:
                async for chunk in self.stream(text, fallback, rate, volume, pitch):
                    yield chunk
                return
            except Exception as e:
                print(f"[!!] Error con fallback {fallback}: {e}")
                continue
        
        raise Exception("[!!] No se pudo generar el audio con ninguna voz disponible")
    
    # Genera y guarda audio en archivo local (opcional)
    async def save(self, text: str, voice: str, output_file: str, rate: str = "+0%", volume: str = "+0%", pitch: str = "+0Hz") -> bool:
        try:
            text = self._validate_text(text)
            self._validate_parameters(rate, volume, pitch)
            
            voice_info = await self.voice_manager.get_voice_info(voice)
            if not voice_info:
                print(f"[!!] Voz '{voice}' no encontrada, usando fallback")
                voice = self.voice_manager.get_fallback_voice()
            
            # Crear directorio si no existe
            Path(output_file).parent.mkdir(parents=True, exist_ok=True)
            
            # Generar audio
            communicate = edge_tts.Communicate(
                text = text,
                voice = voice,
                rate = rate,
                volume = volume,
                pitch = pitch
            )
            
            await communicate.save(output_file)
            
            print(f"[OK] Audio generado: {output_file}")
            print(f" - Voz: {voice}")
            print(f" - Longitud: {len(text)} caracteres")
            return True
        except ValueError as e:
            print(f"[!!] Error de validación: {e}")
            return False
        except Exception as e:
            print(f"[!!] Error generando audio: {e}")
            return False
    
    # Genera audio con sistema de fallback automático y guarda en archivo
    async def save_with_fallback(self, text: str, preferred_voice: str, output_file: str, rate: str = "+0%", volume: str = "+0%", pitch: str = "+0Hz") -> bool:
        print(f"[...] Intentando con voz preferida: {preferred_voice}")
        success = await self.save(text, preferred_voice, output_file, rate, volume, pitch)
        if success:
            return True
        
        # Intentar con fallbacks
        print("[...] Intentando con voces fallback...")
        for i, fallback in enumerate(FALLBACK_VOICES):
            if fallback == preferred_voice:
                continue
            
            print(f" - Intento {i+1}/{len(FALLBACK_VOICES)}: {fallback}")
            success = await self.save(text, fallback, output_file, rate, volume, pitch)
            if success:
                return True
        
        print("[!!] No se pudo generar el audio con ninguna voz disponible")
        return False
    
    # Genera múltiples archivos de audio en batch (guardado local)
    async def batch_save(self, texts: List[str], voice: str, output_dir: str = DEFAULT_OUTPUT_DIR, prefix: str = DEFAULT_PREFIX, rate: str = "+0%", volume: str = "+0%", pitch: str = "+0Hz") -> List[str]:
        if len(texts) > MAX_BATCH_SIZE:
            print(f"[!!] Batch truncado de {len(texts)} a {MAX_BATCH_SIZE} elementos")
            texts = texts[:MAX_BATCH_SIZE]
        
        # Crear directorio de salida
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        generated_files = []
        failed_count = 0
        
        print(f"\n[...] Iniciando generación batch de {len(texts)} audios...")
        print(f" - Directorio: {output_dir}")
        print(f" - Voz: {voice}\n")
        
        for i, text in enumerate(texts, 1):
            output_file = f"{output_dir}/{prefix}_{i:03d}.mp3"
            
            print(f"[{i}/{len(texts)}] Procesando...")
            success = await self.save(text, voice, output_file, rate, volume, pitch)
            
            if success:
                generated_files.append(output_file)
            else:
                failed_count += 1
            print()
        
        # Resumen
        print("=" * 60)
        print(f"[!!] Generación batch completada")
        print(f" - Exitosos: {len(generated_files)}/{len(texts)}")
        if failed_count > 0:
            print(f" - Fallidos: {failed_count}")
        print("=" * 60)
        return generated_files