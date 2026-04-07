"""
RAG Engine for AI Legal Consultation System
Handles document processing, embedding, and retrieval for Vietnamese legal documents
"""

import os
import json
import asyncio
from pathlib import Path
from typing import List, Dict, Any, Optional
import chromadb
from chromadb.config import Settings
import ollama
import PyPDF2
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OllamaEmbeddings
from langchain.vectorstores import Chroma
from langchain.schema import Document
import logging

# Import enhanced RAG engine
from skills.legal_rag.enhanced_rag_engine import EnhancedLegalRAGEngine

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class RAGEngine:
    """RAG Engine for Vietnamese Legal Documents"""
    
    def __init__(self):
        self.vector_db_path = "storage/vector_index"
        self.pdf_laws_path = "storage/pdf_laws"
        self.government_data_path = "storage/government_data"
        self.client = chromadb.PersistentClient(path=self.vector_db_path)
        self.collection_name = "vietnamese_legal_documents"
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len
        )
        
        # Initialize enhanced RAG engine
        self.enhanced_engine = EnhancedLegalRAGEngine()
        
        # Vietnamese legal document patterns
        self.legal_patterns = {
            "document_types": [
                "luât", "nghê dênh", "thông tu", "quyêt dênh", 
                "công vân", "hiên pháp", "pháp luât", "pháp lênh",
                "nghê quyêt", "sân phâm", "diêu luât", "ân lênh"
            ],
            "government_bodies": [
                "quôc hôi", "ûy ban thuong vu quôc hôi", "chû ti?ch nûôc",
                "chính phù", "bô truong", "ubnd", "thành phô", "quân", "phùòng"
            ],
            "legal_terms": [
                "diêu", "khoân", "dîêm", "mûc", "chuong",
                "hiêu lûc", "hiêu quân", "hiêu pháp",
                "trách nhiêm", "quyên", "nghia vu", "biên phap"
            ]
        }
        
        # Ensure directories exist
        Path(self.vector_db_path).mkdir(parents=True, exist_ok=True)
        Path(self.pdf_laws_path).mkdir(parents=True, exist_ok=True)
        Path(self.government_data_path).mkdir(parents=True, exist_ok=True)
    
    async def initialize(self):
        """Initialize the RAG engine"""
        try:
            # Initialize enhanced engine
            await self.enhanced_engine.initialize()
            logger.info("RAG Engine initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize RAG Engine: {str(e)}")
            raise
    
    async def process_document(self, file_path: str) -> Dict[str, Any]:
        """Process a legal document and add to vector database"""
        try:
            # Use enhanced engine for processing
            result = await self.enhanced_engine.process_pdf_document(file_path)
            
            return {
                "status": "success",
                "document_id": result.get("document_id"),
                "chunks_processed": result.get("chunks_processed", 0),
                "metadata": result.get("metadata", {})
            }
        except Exception as e:
            logger.error(f"Error processing document {file_path}: {str(e)}")
            return {
                "status": "error",
                "error": str(e)
            }
    
    async def query(self, question: str) -> str:
        """Query the RAG engine for legal information"""
        try:
            # Use enhanced engine for querying
            result = await self.enhanced_engine.query_legal_question(question)
            
            return result.get("answer", "Xin lôi, tôi không tìm thây thông tin phù h.p.")
        except Exception as e:
            logger.error(f"Error querying RAG engine: {str(e)}")
            return "Xin lôi, có lôi xûy ra khi truy vân thông tin."
    
    async def process_government_data(self) -> Dict[str, Any]:
        """Process government data sources"""
        try:
            # Use enhanced engine for government data processing
            result = await self.enhanced_engine.process_government_data()
            
            return {
                "status": "success",
                "sources_processed": result.get("sources_processed", 0),
                "documents_found": result.get("documents_found", 0),
                "documents_processed": result.get("documents_processed", 0)
            }
        except Exception as e:
            logger.error(f"Error processing government data: {str(e)}")
            return {
                "status": "error",
                "error": str(e)
            }
    
    def _validate_vietnamese_legal_document(self, text: str) -> Dict[str, Any]:
        """Validate Vietnamese legal document"""
        # Use enhanced engine validation
        return self.enhanced_engine._validate_vietnamese_legal_document(text)
    
    def _preprocess_vietnamese_text(self, text: str) -> str:
        """Preprocess Vietnamese text"""
        # Use enhanced engine preprocessing
        return self.enhanced_engine._preprocess_vietnamese_text(text)
    
    async def get_document_stats(self) -> Dict[str, Any]:
        """Get statistics about processed documents"""
        try:
            collection = self.client.get_collection(self.collection_name)
            count = collection.count()
            
            return {
                "total_documents": count,
                "vector_db_path": self.vector_db_path,
                "collection_name": self.collection_name
            }
        except Exception as e:
            logger.error(f"Error getting document stats: {str(e)}")
            return {
                "total_documents": 0,
                "error": str(e)
            }

# Usage example
async def main():
    """Example usage of RAG Engine"""
    engine = RAGEngine()
    await engine.initialize()
    
    # Process a document
    result = await engine.process_document("path/to/legal_document.pdf")
    print(f"Document processing result: {result}")
    
    # Query legal information
    answer = await engine.query("Quy trình xin phép xây nhà dân dâng Phùòng Thù Ðùc?")
    print(f"Legal answer: {answer}")
    
    # Get statistics
    stats = await engine.get_document_stats()
    print(f"Document stats: {stats}")

if __name__ == "__main__":
    asyncio.run(main())