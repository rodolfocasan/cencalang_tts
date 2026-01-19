# voice_manager.py
import edge_tts
from typing import List, Dict, Optional

from .config import DEFAULT_VOICE_CONFIG, FALLBACK_VOICES





class VoiceManager:
    def __init__(self):
        self._voices_cache = None
    
    # Obtiene todas las voces disponibles (usa caché para evitar múltiples llamadas a la API)
    async def get_all_voices(self) -> List[Dict]:
        if self._voices_cache is None:
            try:
                self._voices_cache = await edge_tts.list_voices()
            except Exception as e:
                print(f"[!!] Error obteniendo voces: {e}")
                return []
        return self._voices_cache
    
    # Lista todos los idiomas/locales soportados (Ej. ['es-MX', 'en-US', ...])
    async def get_supported_languages(self) -> List[str]:
        voices = await self.get_all_voices()
        languages = sorted(set(v['Locale'] for v in voices))
        return languages
    
    # Filtra voces por idioma (Ej. 'es', 'en', 'es-MX', ...)
    async def get_voices_by_language(self, language: str) -> List[Dict]:
        voices = await self.get_all_voices()
        return [v for v in voices if v['Locale'].startswith(language)]
    
    # Obtiene solo voces masculinas
    async def get_male_voices(self, language: Optional[str] = None) -> List[Dict]:
        voices = await self.get_all_voices()
        male_voices = [v for v in voices if v['Gender'] == 'Male']
        
        if language:
            male_voices = [v for v in male_voices if v['Locale'].startswith(language)]
        return male_voices
    
    # Obtiene solo voces femeninas
    async def get_female_voices(self, language: Optional[str] = None) -> List[Dict]:
        voices = await self.get_all_voices()
        female_voices = [v for v in voices if v['Gender'] == 'Female']
        
        if language:
            female_voices = [v for v in female_voices if v['Locale'].startswith(language)]
        return female_voices
    
    # Obtiene información detallada de una voz específica
    async def get_voice_info(self, voice_id: str) -> Optional[Dict]:
        voices = await self.get_all_voices()
        for voice in voices:
            if voice['ShortName'] == voice_id:
                return voice
        return None
    
    # Busca voces por nombre, locale o nombre amigable
    async def search_voices(self, query: str) -> List[Dict]:
        voices = await self.get_all_voices()
        query = query.lower()
        return [
            v for v in voices 
            if query in v['ShortName'].lower() or 
               query in v['FriendlyName'].lower() or 
               query in v['Locale'].lower()
        ]
    
    # Obtiene la voz por defecto configurada para un locale
    def get_default_voice(self, locale: str) -> str:
        return DEFAULT_VOICE_CONFIG.get(locale, FALLBACK_VOICES[0])
    
    # Obtiene una voz fallback del listado configurado
    def get_fallback_voice(self, index: int = 0) -> str:
        if 0 <= index < len(FALLBACK_VOICES):
            return FALLBACK_VOICES[index]
        return FALLBACK_VOICES[0]
    
    # Valida si una voz existe
    async def validate_voice(self, voice_id: str) -> bool:
        voice_info = await self.get_voice_info(voice_id)
        return voice_info is not None
    
    async def print_voice_summary(self):
        print("=" * 60)
        print("RESUMEN DE VOCES DISPONIBLES")
        print("=" * 60)
        
        languages = await self.get_supported_languages()
        print(f"\n - Total de idiomas: {len(languages)}")
        
        spanish_voices = await self.get_voices_by_language('es')
        print(f" - Voces en español: {len(spanish_voices)}")
        
        spanish_male = await self.get_male_voices('es')
        spanish_female = await self.get_female_voices('es')
        print(f"   - Masculinas: {len(spanish_male)}")
        print(f"   - Femeninas: {len(spanish_female)}")
        
        print("\n - Primeros 10 idiomas:")
        for lang in languages[:10]:
            count = len(await self.get_voices_by_language(lang))
            print(f"   {lang}: {count} voces")
        print("\n" + "=" * 60)
    
    async def print_voices_by_language(self, language: str, gender: Optional[str] = None):
        print(f"\n{'='*60}")
        print(f"VOCES EN {language.upper()}")
        if gender:
            print(f"Género: {gender}")
        print("=" * 60)
        
        if gender:
            if gender == 'Male':
                voices = await self.get_male_voices(language)
            else:
                voices = await self.get_female_voices(language)
        else:
            voices = await self.get_voices_by_language(language)
        
        for voice in voices:
            gender_icon = "MASCULINAS" if voice['Gender'] == 'Male' else "FEMENINAS"
            print(f"{gender_icon} {voice['ShortName']}")
            print(f"   {voice['FriendlyName']}")
            print()