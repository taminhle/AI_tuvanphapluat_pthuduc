"""
MC Generator - AI Legal Consultation System
Handles D-ID API integration for generating MC avatar videos
"""

import os
import json
import asyncio
import requests
from pathlib import Path
from typing import Dict, Any, Optional
import base64
from datetime import datetime

class MCGenerator:
    """MC Avatar Generator using D-ID API"""
    
    def __init__(self):
        self.api_key = os.getenv("DID_API_KEY", "")
        self.base_url = "https://api.d-id.com"
        self.output_dir = "storage/mc_outputs"
        self.default_avatar = "https://d-id-public-bucket.s3.amazonaws.com/or-anna.jpg"
        
        # Ensure output directory exists
        Path(self.output_dir).mkdir(parents=True, exist_ok=True)
    
    async def generate_avatar_video(
        self, 
        text: str, 
        avatar_url: Optional[str] = None,
        voice_config: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """Generate MC avatar video using D-ID API"""
        
        try:
            if not self.api_key:
                return {
                    "status": "error",
                    "message": "D-ID API key not configured"
                }
            
            # Prepare request payload
            payload = {
                "script": {
                    "type": "text",
                    "input": text,
                    "provider": {
                        "type": "microsoft",
                        "voice_id": "vi-VN-HoaiMyNeural"  # Vietnamese female voice
                    }
                },
                "config": {
                    "fluent": True,
                    "pad_audio": 0.0
                },
                "source_url": avatar_url or self.default_avatar
            }
            
            # Override voice config if provided
            if voice_config:
                payload["script"]["provider"].update(voice_config)
            
            # Create talk request
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            response = requests.post(
                f"{self.base_url}/talks",
                headers=headers,
                json=payload
            )
            
            if response.status_code != 201:
                return {
                    "status": "error",
                    "message": f"D-ID API error: {response.text}"
                }
            
            talk_data = response.json()
            talk_id = talk_data["id"]
            
            # Poll for completion
            video_url = await self._poll_for_completion(talk_id, headers)
            
            if video_url:
                # Download video
                local_path = await self._download_video(video_url, talk_id)
                
                return {
                    "status": "success",
                    "talk_id": talk_id,
                    "video_url": video_url,
                    "local_path": local_path,
                    "duration": talk_data.get("duration", 0)
                }
            else:
                return {
                    "status": "error",
                    "message": "Video generation timed out or failed"
                }
                
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error generating avatar video: {str(e)}"
            }
    
    async def _poll_for_completion(self, talk_id: str, headers: Dict) -> Optional[str]:
        """Poll D-ID API for video completion"""
        max_attempts = 30  # 5 minutes max wait
        attempt = 0
        
        while attempt < max_attempts:
            try:
                response = requests.get(
                    f"{self.base_url}/talks/{talk_id}",
                    headers=headers
                )
                
                if response.status_code == 200:
                    data = response.json()
                    status = data.get("status")
                    
                    if status == "done":
                        return data.get("result_url")
                    elif status == "error":
                        return None
                
                await asyncio.sleep(10)  # Wait 10 seconds
                attempt += 1
                
            except Exception as e:
                print(f"Polling error: {e}")
                await asyncio.sleep(10)
                attempt += 1
        
        return None
    
    async def _download_video(self, video_url: str, talk_id: str) -> str:
        """Download generated video to local storage"""
        try:
            response = requests.get(video_url, stream=True)
            if response.status_code == 200:
                filename = f"mc_video_{talk_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
                local_path = os.path.join(self.output_dir, filename)
                
                with open(local_path, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        f.write(chunk)
                
                return local_path
            else:
                raise Exception(f"Download failed with status {response.status_code}")
                
        except Exception as e:
            print(f"Download error: {e}")
            return ""
    
    async def create_custom_avatar(self, image_path: str, name: str) -> Dict[str, Any]:
        """Create custom avatar from uploaded image"""
        try:
            # Read and encode image
            with open(image_path, 'rb') as f:
                image_data = base64.b64encode(f.read()).decode()
            
            payload = {
                "name": name,
                "image": f"data:image/jpeg;base64,{image_data}"
            }
            
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            response = requests.post(
                f"{self.base_url}/avatars",
                headers=headers,
                json=payload
            )
            
            if response.status_code == 201:
                avatar_data = response.json()
                return {
                    "status": "success",
                    "avatar_id": avatar_data["id"],
                    "avatar_url": avatar_data.get("source_url", "")
                }
            else:
                return {
                    "status": "error",
                    "message": f"Avatar creation failed: {response.text}"
                }
                
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error creating custom avatar: {str(e)}"
            }
    
    async def list_avatars(self) -> Dict[str, Any]:
        """List available avatars"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            response = requests.get(
                f"{self.base_url}/avatars",
                headers=headers
            )
            
            if response.status_code == 200:
                avatars = response.json()
                return {
                    "status": "success",
                    "avatars": avatars
                }
            else:
                return {
                    "status": "error",
                    "message": f"Failed to list avatars: {response.text}"
                }
                
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error listing avatars: {str(e)}"
            }
    
    async def delete_avatar(self, avatar_id: str) -> Dict[str, Any]:
        """Delete an avatar"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            response = requests.delete(
                f"{self.base_url}/avatars/{avatar_id}",
                headers=headers
            )
            
            if response.status_code == 204:
                return {
                    "status": "success",
                    "message": f"Avatar {avatar_id} deleted successfully"
                }
            else:
                return {
                    "status": "error",
                    "message": f"Failed to delete avatar: {response.text}"
                }
                
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error deleting avatar: {str(e)}"
            }
    
    async def get_api_usage(self) -> Dict[str, Any]:
        """Get D-ID API usage statistics"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            response = requests.get(
                f"{self.base_url}/usage",
                headers=headers
            )
            
            if response.status_code == 200:
                usage = response.json()
                return {
                    "status": "success",
                    "usage": usage
                }
            else:
                return {
                    "status": "error",
                    "message": f"Failed to get usage: {response.text}"
                }
                
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error getting usage: {str(e)}"
            }
