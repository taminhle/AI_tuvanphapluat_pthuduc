"""
TTS Engine for AI Legal Consultation System
Converts text to speech for Vietnamese legal consultation responses
"""

import os
import asyncio
from pathlib import Path
from typing import Dict, Any, Optional
import logging
import tempfile
import uuid
from datetime import datetime

# Try to import TTS libraries
try:
    import pyttsx3
    TTS_AVAILABLE = True
except ImportError:
    TTS_AVAILABLE = False
    logging.warning("pyttsx3 not available, TTS functionality will be limited")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class TTSEngine:
    """Text-to-Speech Engine for Vietnamese Legal Consultation"""
    
    def __init__(self):
        self.output_dir = "storage/mc_outputs"
        self.temp_dir = tempfile.gettempdir()
        
        # Ensure output directory exists
        Path(self.output_dir).mkdir(parents=True, exist_ok=True)
        
        # TTS configuration
        self.tts_config = {
            "rate": 150,  # Speech rate
            "volume": 0.9,  # Volume level
            "voice_id": None  # Will be set based on available Vietnamese voices
        }
        
        # Initialize TTS engine
        self.engine = None
        self._initialize_tts()
    
    def _initialize_tts(self):
        """Initialize TTS engine with Vietnamese voice support"""
        if not TTS_AVAILABLE:
            logger.warning("TTS not available, using fallback")
            return
        
        try:
            self.engine = pyttsx3.init()
            
            # Get available voices
            voices = self.engine.getProperty('voices')
            vietnamese_voice = None
            
            # Try to find Vietnamese voice
            for voice in voices:
                voice_id = voice.id.lower()
                if 'vietnamese' in voice_id or 'vi' in voice_id or 'vietnam' in voice_id:
                    vietnamese_voice = voice
                    break
            
            # Set Vietnamese voice if found, otherwise use default
            if vietnamese_voice:
                self.engine.setProperty('voice', vietnamese_voice.id)
                self.tts_config["voice_id"] = vietnamese_voice.id
                logger.info(f"Using Vietnamese voice: {vietnamese_voice.name}")
            else:
                logger.warning("No Vietnamese voice found, using default voice")
            
            # Set speech properties
            self.engine.setProperty('rate', self.tts_config["rate"])
            self.engine.setProperty('volume', self.tts_config["volume"])
            
        except Exception as e:
            logger.error(f"Failed to initialize TTS engine: {str(e)}")
            self.engine = None
    
    async def text_to_speech(self, text: str, output_filename: Optional[str] = None) -> str:
        """Convert text to speech and save as audio file"""
        try:
            if not self.engine:
                # Fallback: create a dummy audio file
                return await self._create_dummy_audio(text, output_filename)
            
            # Generate filename if not provided
            if not output_filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_filename = f"tts_{timestamp}_{uuid.uuid4().hex[:8]}.mp3"
            
            output_path = Path(self.output_dir) / output_filename
            
            # Convert text to speech
            def save_speech():
                self.engine.save_to_file(text, str(output_path))
                self.engine.runAndWait()
            
            # Run in thread to avoid blocking
            loop = asyncio.get_event_loop()
            await loop.run_in_executor(None, save_speech)
            
            if output_path.exists():
                logger.info(f"TTS audio saved to: {output_path}")
                return str(output_path)
            else:
                logger.error("Failed to save TTS audio")
                return await self._create_dummy_audio(text, output_filename)
                
        except Exception as e:
            logger.error(f"Error in text_to_speech: {str(e)}")
            return await self._create_dummy_audio(text, output_filename)
    
    async def _create_dummy_audio(self, text: str, output_filename: Optional[str] = None) -> str:
        """Create a dummy audio file as fallback"""
        try:
            if not output_filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_filename = f"dummy_{timestamp}_{uuid.uuid4().hex[:8]}.mp3"
            
            output_path = Path(self.output_dir) / output_filename
            
            # Create a simple text file as placeholder (in real implementation, would generate audio)
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(f"TTS Placeholder\nText: {text}\nTimestamp: {datetime.now()}")
            
            logger.info(f"Dummy TTS file created: {output_path}")
            return str(output_path)
            
        except Exception as e:
            logger.error(f"Error creating dummy audio: {str(e)}")
            raise
    
    async def get_available_voices(self) -> Dict[str, Any]:
        """Get list of available TTS voices"""
        try:
            if not self.engine:
                return {"voices": [], "error": "TTS not available"}
            
            voices = self.engine.getProperty('voices')
            voice_list = []
            
            for voice in voices:
                voice_info = {
                    "id": voice.id,
                    "name": voice.name,
                    "gender": voice.gender,
                    "languages": getattr(voice, 'languages', [])
                }
                voice_list.append(voice_info)
            
            return {
                "voices": voice_list,
                "current_voice": self.tts_config.get("voice_id"),
                "tts_available": TTS_AVAILABLE
            }
            
        except Exception as e:
            logger.error(f"Error getting voices: {str(e)}")
            return {"voices": [], "error": str(e)}
    
    async def set_voice(self, voice_id: str) -> bool:
        """Set TTS voice by ID"""
        try:
            if not self.engine:
                logger.warning("TTS not available")
                return False
            
            self.engine.setProperty('voice', voice_id)
            self.tts_config["voice_id"] = voice_id
            logger.info(f"Voice set to: {voice_id}")
            return True
            
        except Exception as e:
            logger.error(f"Error setting voice: {str(e)}")
            return False
    
    async def set_speech_rate(self, rate: int) -> bool:
        """Set speech rate"""
        try:
            if not self.engine:
                logger.warning("TTS not available")
                return False
            
            # Validate rate range
            if rate < 50 or rate > 300:
                logger.warning("Speech rate should be between 50 and 300")
                return False
            
            self.engine.setProperty('rate', rate)
            self.tts_config["rate"] = rate
            logger.info(f"Speech rate set to: {rate}")
            return True
            
        except Exception as e:
            logger.error(f"Error setting speech rate: {str(e)}")
            return False
    
    async def set_volume(self, volume: float) -> bool:
        """Set volume level"""
        try:
            if not self.engine:
                logger.warning("TTS not available")
                return False
            
            # Validate volume range
            if volume < 0.0 or volume > 1.0:
                logger.warning("Volume should be between 0.0 and 1.0")
                return False
            
            self.engine.setProperty('volume', volume)
            self.tts_config["volume"] = volume
            logger.info(f"Volume set to: {volume}")
            return True
            
        except Exception as e:
            logger.error(f"Error setting volume: {str(e)}")
            return False
    
    async def test_tts(self, test_text: str = "Xin chào, tôi là MC pháp lý.") -> str:
        """Test TTS functionality"""
        try:
            logger.info("Testing TTS functionality...")
            result = await self.text_to_speech(test_text)
            logger.info(f"TTS test completed: {result}")
            return result
        except Exception as e:
            logger.error(f"TTS test failed: {str(e)}")
            raise
    
    async def cleanup(self):
        """Cleanup TTS resources"""
        try:
            if self.engine:
                self.engine.stop()
            logger.info("TTS engine cleaned up")
        except Exception as e:
            logger.error(f"Error during cleanup: {str(e)}")

# Usage example
async def main():
    """Example usage of TTS Engine"""
    tts = TTSEngine()
    
    # Test TTS
    audio_path = await tts.test_tts("Chào quý dân, tôi là MC pháp lý.")
    print(f"Audio saved to: {audio_path}")
    
    # Get available voices
    voices = await tts.get_available_voices()
    print(f"Available voices: {voices}")
    
    # Cleanup
    await tts.cleanup()

if __name__ == "__main__":
    asyncio.run(main())