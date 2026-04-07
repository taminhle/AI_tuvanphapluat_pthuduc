"""
MC Animator for AI Legal Consultation System
Generates animated MC (Master of Ceremonies) videos for legal consultation responses
"""

import os
import asyncio
from pathlib import Path
from typing import Dict, Any, Optional
import logging
import tempfile
import uuid
from datetime import datetime
import json

# Try to import video processing libraries
try:
    import cv2
    import numpy as np
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False
    logging.warning("OpenCV not available, video processing will be limited")

try:
    from PIL import Image, ImageDraw, ImageFont
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    logging.warning("PIL not available, image processing will be limited")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class MCAnimator:
    """MC Animator for generating animated legal consultation videos"""
    
    def __init__(self):
        self.output_dir = "storage/mc_outputs"
        self.temp_dir = tempfile.gettempdir()
        
        # Ensure output directory exists
        Path(self.output_dir).mkdir(parents=True, exist_ok=True)
        
        # Animation configuration
        self.animation_config = {
            "fps": 24,
            "width": 800,
            "height": 600,
            "duration": 5,  # seconds
            "background_color": (255, 255, 255),  # White
            "text_color": (0, 0, 0),  # Black
            "font_size": 32
        }
        
        # MC avatar configuration
        self.mc_config = {
            "name": "MC Pháp Lý",
            "position": "left",  # left, center, right
            "size": (200, 300),  # width, height
            "animation_type": "talking"  # talking, idle, pointing
        }
        
        # Initialize video processing
        self.video_writer = None
        self._initialize_video_processing()
    
    def _initialize_video_processing(self):
        """Initialize video processing capabilities"""
        if not CV2_AVAILABLE:
            logger.warning("OpenCV not available, video processing limited")
            return
        
        try:
            # Test video writer
            test_path = Path(self.temp_dir) / "test_video.mp4"
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            test_writer = cv2.VideoWriter(
                str(test_path),
                fourcc,
                self.animation_config["fps"],
                (self.animation_config["width"], self.animation_config["height"])
            )
            test_writer.release()
            
            # Clean up test file
            if test_path.exists():
                test_path.unlink()
            
            logger.info("Video processing initialized successfully")
            
        except Exception as e:
            logger.error(f"Failed to initialize video processing: {str(e)}")
            CV2_AVAILABLE = False
    
    async def generate_animation(self, text: str, audio_path: str, output_filename: Optional[str] = None) -> str:
        """Generate MC animation video"""
        try:
            if not CV2_AVAILABLE:
                # Fallback: create a dummy video file
                return await self._create_dummy_video(text, audio_path, output_filename)
            
            # Generate filename if not provided
            if not output_filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_filename = f"mc_animation_{timestamp}_{uuid.uuid4().hex[:8]}.mp4"
            
            output_path = Path(self.output_dir) / output_filename
            
            # Create animation
            def create_video():
                return self._create_mc_video(text, audio_path, output_path)
            
            # Run in thread to avoid blocking
            loop = asyncio.get_event_loop()
            await loop.run_in_executor(None, create_video)
            
            if output_path.exists():
                logger.info(f"MC animation saved to: {output_path}")
                return str(output_path)
            else:
                logger.error("Failed to save MC animation")
                return await self._create_dummy_video(text, audio_path, output_filename)
                
        except Exception as e:
            logger.error(f"Error in generate_animation: {str(e)}")
            return await self._create_dummy_video(text, audio_path, output_filename)
    
    def _create_mc_video(self, text: str, audio_path: str, output_path: Path):
        """Create MC video with text overlay"""
        try:
            # Initialize video writer
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            video_writer = cv2.VideoWriter(
                str(output_path),
                fourcc,
                self.animation_config["fps"],
                (self.animation_config["width"], self.animation_config["height"])
            )
            
            # Calculate video duration based on text length
            # Rough estimate: 150 words per minute
            word_count = len(text.split())
            duration = max(3, word_count / 150 * 60)  # Minimum 3 seconds
            total_frames = int(duration * self.animation_config["fps"])
            
            # Create frames
            for frame_num in range(total_frames):
                # Create background
                frame = np.full(
                    (self.animation_config["height"], self.animation_config["width"], 3),
                    self.animation_config["background_color"],
                    dtype=np.uint8
                )
                
                # Add MC avatar placeholder
                self._add_mc_avatar_placeholder(frame, frame_num, total_frames)
                
                # Add text overlay
                self._add_text_overlay(frame, text, frame_num, total_frames)
                
                # Add government branding
                self._add_government_branding(frame)
                
                # Write frame
                video_writer.write(frame)
            
            # Release video writer
            video_writer.release()
            
        except Exception as e:
            logger.error(f"Error creating MC video: {str(e)}")
            raise
    
    def _add_mc_avatar_placeholder(self, frame, frame_num, total_frames):
        """Add MC avatar placeholder to frame"""
        try:
            # Create a simple rectangle as MC placeholder
            avatar_x = 50
            avatar_y = 150
            avatar_width, avatar_height = self.mc_config["size"]
            
            # Draw avatar rectangle
            cv2.rectangle(
                frame,
                (avatar_x, avatar_y),
                (avatar_x + avatar_width, avatar_y + avatar_height),
                (100, 100, 100),  # Gray color
                -1  # Filled
            )
            
            # Add "MC" text
            cv2.putText(
                frame,
                "MC",
                (avatar_x + avatar_width//2 - 30, avatar_y + avatar_height//2),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255, 255, 255),  # White text
                2
            )
            
            # Add simple animation (slight movement)
            offset = int(5 * np.sin(frame_num * 0.1))  # Gentle oscillation
            avatar_y += offset
            
        except Exception as e:
            logger.error(f"Error adding MC avatar: {str(e)}")
    
    def _add_text_overlay(self, frame, text, frame_num, total_frames):
        """Add text overlay to frame"""
        try:
            # Split text into lines
            max_chars_per_line = 40
            lines = []
            words = text.split()
            current_line = ""
            
            for word in words:
                if len(current_line + word) <= max_chars_per_line:
                    current_line += word + " "
                else:
                    lines.append(current_line.strip())
                    current_line = word + " "
            if current_line:
                lines.append(current_line.strip())
            
            # Calculate text position
            text_x = 300  # Right side of MC avatar
            text_y = 200
            line_height = 40
            
            # Add each line
            for i, line in enumerate(lines[:5]):  # Max 5 lines
                if text_y + i * line_height > self.animation_config["height"] - 50:
                    break
                
                cv2.putText(
                    frame,
                    line,
                    (text_x, text_y + i * line_height),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    self.animation_config["text_color"],
                    2
                )
            
        except Exception as e:
            logger.error(f"Error adding text overlay: {str(e)}")
    
    def _add_government_branding(self, frame):
        """Add government branding to frame"""
        try:
            # Add "UBND Phùòng Thù Ðùc" branding
            cv2.putText(
                frame,
                "UBND Phùòng Thù Ðùc",
                (self.animation_config["width"] - 300, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (196, 30, 58),  # Government red
                2
            )
            
            # Add timestamp
            timestamp = datetime.now().strftime("%H:%M:%S")
            cv2.putText(
                frame,
                timestamp,
                (10, self.animation_config["height"] - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.5,
                (100, 100, 100),  # Gray
                1
            )
            
        except Exception as e:
            logger.error(f"Error adding government branding: {str(e)}")
    
    async def _create_dummy_video(self, text: str, audio_path: str, output_filename: Optional[str] = None) -> str:
        """Create a dummy video file as fallback"""
        try:
            if not output_filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_filename = f"dummy_mc_{timestamp}_{uuid.uuid4().hex[:8]}.mp4"
            
            output_path = Path(self.output_dir) / output_filename
            
            # Create a simple text file as placeholder (in real implementation, would generate video)
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(f"MC Animation Placeholder\n")
                f.write(f"Text: {text}\n")
                f.write(f"Audio: {audio_path}\n")
                f.write(f"Timestamp: {datetime.now()}\n")
                f.write(f"MC: {self.mc_config['name']}\n")
                f.write(f"Duration: {self.animation_config['duration']}s\n")
            
            logger.info(f"Dummy MC video created: {output_path}")
            return str(output_path)
            
        except Exception as e:
            logger.error(f"Error creating dummy video: {str(e)}")
            raise
    
    async def get_animation_config(self) -> Dict[str, Any]:
        """Get current animation configuration"""
        return {
            "animation_config": self.animation_config,
            "mc_config": self.mc_config,
            "video_processing_available": CV2_AVAILABLE,
            "image_processing_available": PIL_AVAILABLE
        }
    
    async def set_animation_config(self, config: Dict[str, Any]) -> bool:
        """Update animation configuration"""
        try:
            if "fps" in config:
                self.animation_config["fps"] = max(1, min(60, config["fps"]))
            
            if "duration" in config:
                self.animation_config["duration"] = max(1, min(30, config["duration"]))
            
            if "font_size" in config:
                self.animation_config["font_size"] = max(12, min(72, config["font_size"]))
            
            logger.info("Animation configuration updated")
            return True
            
        except Exception as e:
            logger.error(f"Error updating animation config: {str(e)}")
            return False
    
    async def set_mc_config(self, config: Dict[str, Any]) -> bool:
        """Update MC configuration"""
        try:
            if "name" in config:
                self.mc_config["name"] = config["name"]
            
            if "position" in config:
                if config["position"] in ["left", "center", "right"]:
                    self.mc_config["position"] = config["position"]
            
            if "animation_type" in config:
                if config["animation_type"] in ["talking", "idle", "pointing"]:
                    self.mc_config["animation_type"] = config["animation_type"]
            
            logger.info("MC configuration updated")
            return True
            
        except Exception as e:
            logger.error(f"Error updating MC config: {str(e)}")
            return False
    
    async def test_animation(self, test_text: str = "Chào quý dân, tôi là MC pháp lý.") -> str:
        """Test animation functionality"""
        try:
            logger.info("Testing MC animation...")
            
            # Create dummy audio path
            dummy_audio = Path(self.output_dir) / "test_audio.mp3"
            with open(dummy_audio, 'w') as f:
                f.write("Dummy audio file")
            
            result = await self.generate_animation(test_text, str(dummy_audio))
            
            # Clean up dummy audio
            if dummy_audio.exists():
                dummy_audio.unlink()
            
            logger.info(f"Animation test completed: {result}")
            return result
            
        except Exception as e:
            logger.error(f"Animation test failed: {str(e)}")
            raise
    
    async def cleanup(self):
        """Cleanup animation resources"""
        try:
            if self.video_writer:
                self.video_writer.release()
            logger.info("MC animator cleaned up")
        except Exception as e:
            logger.error(f"Error during cleanup: {str(e)}")

# Usage example
async def main():
    """Example usage of MC Animator"""
    animator = MCAnimator()
    
    # Test animation
    video_path = await animator.test_animation("Chào quý dân, tôi là MC pháp lý.")
    print(f"Video saved to: {video_path}")
    
    # Get configuration
    config = await animator.get_animation_config()
    print(f"Animation config: {config}")
    
    # Cleanup
    await animator.cleanup()

if __name__ == "__main__":
    asyncio.run(main())