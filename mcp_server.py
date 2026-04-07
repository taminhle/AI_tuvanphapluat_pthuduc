"""
MCP Server for AI Legal Consultation System
Handles local PDF processing and document management
"""

import asyncio
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional
import logging
from datetime import datetime

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from skills.legal_rag.enhanced_rag_engine import EnhancedLegalRAGEngine
from skills.mc_generator.mc_generator import MCGenerator

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class LegalConsultationMCP:
    """MCP Server for AI Legal Consultation System"""
    
    def __init__(self):
        self.rag_engine = EnhancedLegalRAGEngine()
        self.mc_generator = MCGenerator()
        self.server_info = {
            "name": "AI Legal Consultation MCP",
            "version": "1.0.0",
            "description": "MCP Server for AI Legal Consultation System - Phùòng Thù Ðùc",
            "capabilities": [
                "pdf_processing",
                "document_indexing",
                "legal_qa",
                "mc_generation",
                "avatar_management"
            ]
        }
    
    async def initialize(self):
        """Initialize MCP server and components"""
        try:
            logger.info("Initializing AI Legal Consultation MCP Server...")
            
            # Initialize RAG engine
            await self.rag_engine.initialize()
            logger.info("RAG engine initialized")
            
            # Check D-ID API key
            if not os.getenv("DID_API_KEY"):
                logger.warning("D-ID API key not configured")
            
            logger.info("MCP Server initialized successfully")
            return True
            
        except Exception as e:
            logger.error(f"Failed to initialize MCP server: {e}")
            return False
    
    async def process_pdf_document(self, file_path: str) -> Dict[str, Any]:
        """Process and index PDF document"""
        try:
            logger.info(f"Processing PDF document: {file_path}")
            
            # Validate file exists
            if not os.path.exists(file_path):
                return {
                    "success": False,
                    "error": f"File not found: {file_path}"
                }
            
            # Process with RAG engine
            result = await self.rag_engine.process_document(file_path)
            
            if result.get("status") == "success":
                logger.info(f"Document processed successfully: {result}")
                return {
                    "success": True,
                    "message": result.get("message"),
                    "chunks_processed": result.get("chunks_processed"),
                    "document_name": result.get("document_name")
                }
            else:
                logger.error(f"Document processing failed: {result}")
                return {
                    "success": False,
                    "error": result.get("message")
                }
                
        except Exception as e:
            logger.error(f"Error processing PDF document: {e}")
            return {
                "success": False,
                "error": str(e)
            }
    
    async def ask_legal_question(self, question: str) -> Dict[str, Any]:
        """Answer legal question using RAG"""
        try:
            logger.info(f"Processing legal question: {question}")
            
            # Get answer from RAG engine
            answer = await self.rag_engine.query(question)
            
            # Generate MC response
            mc_result = await self.mc_generator.generate_avatar_video(
                text=answer,
                voice_config={
                    "provider": "microsoft",
                    "voice_id": "vi-VN-HoaiMyNeural"
                }
            )
            
            if mc_result.get("status") == "success":
                logger.info("Legal question answered successfully")
                return {
                    "success": True,
                    "text_response": answer,
                    "audio_url": mc_result.get("local_path"),
                    "video_url": mc_result.get("local_path"),
                    "mc_talk_id": mc_result.get("talk_id")
                }
            else:
                logger.warning(f"MC generation failed: {mc_result}")
                return {
                    "success": True,
                    "text_response": answer,
                    "audio_url": None,
                    "video_url": None,
                    "mc_error": mc_result.get("message")
                }
                
        except Exception as e:
            logger.error(f"Error answering legal question: {e}")
            return {
                "success": False,
                "error": str(e)
            }
    
    async def get_document_list(self) -> Dict[str, Any]:
        """Get list of indexed documents"""
        try:
            documents = await self.rag_engine.get_document_list()
            return {
                "success": True,
                "documents": documents
            }
        except Exception as e:
            logger.error(f"Error getting document list: {e}")
            return {
                "success": False,
                "error": str(e)
            }
    
    async def delete_document(self, document_name: str) -> Dict[str, Any]:
        """Delete document from knowledge base"""
        try:
            result = await self.rag_engine.delete_document(document_name)
            return {
                "success": result.get("status") == "success",
                "message": result.get("message")
            }
        except Exception as e:
            logger.error(f"Error deleting document: {e}")
            return {
                "success": False,
                "error": str(e)
            }
    
    async def create_avatar(self, name: str, image_path: str) -> Dict[str, Any]:
        """Create custom MC avatar"""
        try:
            result = await self.mc_generator.create_custom_avatar(name, image_path)
            return {
                "success": result.get("status") == "success",
                "avatar_id": result.get("avatar_id"),
                "avatar_url": result.get("avatar_url"),
                "message": result.get("message")
            }
        except Exception as e:
            logger.error(f"Error creating avatar: {e}")
            return {
                "success": False,
                "error": str(e)
            }
    
    async def list_avatars(self) -> Dict[str, Any]:
        """List available avatars"""
        try:
            result = await self.mc_generator.list_avatars()
            return {
                "success": result.get("status") == "success",
                "avatars": result.get("avatars", [])
            }
        except Exception as e:
            logger.error(f"Error listing avatars: {e}")
            return {
                "success": False,
                "error": str(e)
            }
    
    async def delete_avatar(self, avatar_id: str) -> Dict[str, Any]:
        """Delete avatar"""
        try:
            result = await self.mc_generator.delete_avatar(avatar_id)
            return {
                "success": result.get("status") == "success",
                "message": result.get("message")
            }
        except Exception as e:
            logger.error(f"Error deleting avatar: {e}")
            return {
                "success": False,
                "error": str(e)
            }
    
    async def get_server_status(self) -> Dict[str, Any]:
        """Get server status and statistics"""
        try:
            # Get document count
            doc_result = await self.get_document_list()
            document_count = len(doc_result.get("documents", []))
            
            # Get avatar count
            avatar_result = await self.list_avatars()
            avatar_count = len(avatar_result.get("avatars", []))
            
            # Get API usage
            usage_result = await self.mc_generator.get_api_usage()
            
            return {
                "success": True,
                "server_info": self.server_info,
                "status": {
                    "uptime": "running",
                    "timestamp": datetime.now().isoformat(),
                    "documents_indexed": document_count,
                    "avatars_available": avatar_count,
                    "api_usage": usage_result.get("usage", {})
                }
            }
        except Exception as e:
            logger.error(f"Error getting server status: {e}")
            return {
                "success": False,
                "error": str(e)
            }

# MCP Server Protocol Implementation
class MCPServer:
    """MCP Server Protocol Handler"""
    
    def __init__(self):
        self.legal_mcp = LegalConsultationMCP()
        self.initialized = False
    
    async def initialize(self):
        """Initialize MCP server"""
        success = await self.legal_mcp.initialize()
        self.initialized = success
        return success
    
    async def handle_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """Handle MCP request"""
        if not self.initialized:
            return {
                "error": "Server not initialized"
            }
        
        method = request.get("method")
        params = request.get("params", {})
        
        try:
            if method == "process_pdf":
                return await self.legal_mcp.process_pdf_document(params.get("file_path"))
            
            elif method == "ask_question":
                return await self.legal_mcp.ask_legal_question(params.get("question"))
            
            elif method == "list_documents":
                return await self.legal_mcp.get_document_list()
            
            elif method == "delete_document":
                return await self.legal_mcp.delete_document(params.get("document_name"))
            
            elif method == "create_avatar":
                return await self.legal_mcp.create_avatar(
                    params.get("name"),
                    params.get("image_path")
                )
            
            elif method == "list_avatars":
                return await self.legal_mcp.list_avatars()
            
            elif method == "delete_avatar":
                return await self.legal_mcp.delete_avatar(params.get("avatar_id"))
            
            elif method == "get_status":
                return await self.legal_mcp.get_server_status()
            
            else:
                return {
                    "error": f"Unknown method: {method}"
                }
                
        except Exception as e:
            logger.error(f"Error handling request {method}: {e}")
            return {
                "error": str(e)
            }

# Main server loop
async def main():
    """Main MCP server entry point"""
    server = MCPServer()
    
    # Initialize server
    if not await server.initialize():
        logger.error("Failed to initialize MCP server")
        sys.exit(1)
    
    logger.info("AI Legal Consultation MCP Server started")
    
    # Simple stdin/stdout protocol for MCP
    try:
        while True:
            # Read request from stdin
            line = await asyncio.get_event_loop().run_in_executor(
                None, sys.stdin.readline
            )
            
            if not line:
                break
            
            try:
                request = json.loads(line.strip())
                response = await server.handle_request(request)
                
                # Send response to stdout
                print(json.dumps(response))
                sys.stdout.flush()
                
            except json.JSONDecodeError:
                error_response = {
                    "error": "Invalid JSON request"
                }
                print(json.dumps(error_response))
                sys.stdout.flush()
                
    except KeyboardInterrupt:
        logger.info("MCP Server stopped by user")
    except Exception as e:
        logger.error(f"MCP Server error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
