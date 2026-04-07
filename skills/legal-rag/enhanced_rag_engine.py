"""
Vietnamese Legal Document Processor - Enhanced RAG Engine
Supports multiple data sources: PDF files, government websites, and custom documents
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
import aiohttp
from bs4 import BeautifulSoup
import re
from datetime import datetime
import logging

# Import government sources scraper
from .vietnam_government_sources import VietnameseGovernmentDataSources
from .vietnamese_font_handler import VietnameseFontHandler

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class EnhancedLegalRAGEngine:
    """Enhanced RAG Engine for Vietnamese Legal Documents"""
    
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
        
        # Initialize Vietnamese font handler
        self.font_handler = VietnameseFontHandler()
        
        # Vietnamese legal document patterns
        self.legal_patterns = {
            "document_types": [
                "luâ?t", "nghê? dê?nh", "thông tu?", "quyêt dê?nh", 
                "công vân", "hiê'n pháp", "pháp luâ?t", "pháp lênh",
                "nghê? quyêt", "sâ?n phâm", "diêu luâ?t", "ân lênh",
                "dû? thao", "tiêu chuân", "bân án", "công vân"
            ],
            "government_bodies": [
                "quân hôi", "ûy ban thuong vu? quân hôi", "chû? ti?ch nû?ô?c",
                "chû? ti?ch quân hôi", "thû? tu?ng", "bô? truong", "chánh án",
                "viên kiêm sat", "ûy ban nhân dân", "hô?i dông nhân dân",
                "bô? công an", "bô? quôc phòng", "bô? ngoai giao",
                "bô? tài chính", "bô? tu? pháp", "bô? giáo duc",
                "bô? y tê?", "bô? giao thông", "bô? xây dû?ng",
                "bô? nông nghiê?p", "bô? công thuong", "bô? khoa hoc"
            ],
            "legal_terms": [
                "diêu", "khoân", "diêm", "mû?c", "chuong", "phâ?n",
                "hiêu?u lû?c", "hiêu?u quâ?n", "hiêu?u pháp", "trách nhiêm",
                "quyên", "nghia vu?", "biên phap", "xû phat", "quyêt dê?nh",
                "thoa thuân", "hôp dô?ng", "tô? giac", "khang dinh", "chung thuc"
            ]
        }
        
        # Thu Vien Phap Luat specific patterns
        self.tvpl_patterns = {
            "special_categories": [
                "van-ban-moi", "tra-cuu-phap-luat-moi", "dû? thao", 
                "tiêu chuân", "bân án", "hôi dâ?p", "xû? pha?t"
            ],
            "content_types": [
                "luat su", "chuyên gia", "phân tích", "hôi dâ?p",
                "binh luân", "huong dân", "tin tuc", "sû? kiên"
            ]
        }
        
        # Initialize collection
        try:
            self.collection = self.client.get_collection(name=self.collection_name)
        except:
            self.collection = self.client.create_collection(
                name=self.collection_name,
                metadata={"hnsw:space": "cosine"}
            )
    
    async def process_pdf_document(self, file_path: str) -> Dict[str, Any]:
        """Process PDF legal document with enhanced Vietnamese support"""
        try:
            # Extract text from PDF
            text_content = await self._extract_pdf_text(file_path)
            
            # Validate Vietnamese legal document
            validation_result = self._validate_vietnamese_legal_document(text_content)
            
            if not validation_result["is_valid"]:
                return {
                    "status": "error",
                    "message": f"Document validation failed: {validation_result['errors']}"
                }
            
            # Fix Vietnamese encoding and preprocess text
            fixed_text = self.font_handler.fix_vietnamese_encoding(text_content)
            processed_text = self._preprocess_vietnamese_text(fixed_text)
            
            # Split into chunks
            chunks = self.text_splitter.split_text(processed_text)
            
            # Generate documents with metadata
            documents = []
            for i, chunk in enumerate(chunks):
                doc = Document(
                    page_content=chunk,
                    metadata={
                        "source": Path(file_path).name,
                        "chunk_id": i,
                        "page": i // 3,
                        "document_type": validation_result["document_type"],
                        "government_body": validation_result["government_body"],
                        "issue_date": validation_result["issue_date"],
                        "document_number": validation_result["document_number"],
                        "language": "vietnamese",
                        "source_type": "pdf"
                    }
                )
                documents.append(doc)
            
            # Add to vector database
            await self._add_documents_to_db(documents)
            
            return {
                "status": "success",
                "message": f"PDF document processed successfully",
                "chunks_processed": len(chunks),
                "document_name": Path(file_path).name,
                "validation": validation_result
            }
            
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error processing PDF document: {str(e)}"
            }
    
    async def process_government_data(self, force_refresh: bool = False) -> Dict[str, Any]:
        """Process data from Vietnamese government websites"""
        try:
            # Check if we have recent data
            data_file = Path(self.government_data_path) / "formatted_documents.json"
            
            if not force_refresh and data_file.exists():
                # Check file age (refresh if older than 7 days)
                file_age = datetime.now().timestamp() - data_file.stat().st_mtime
                if file_age < 7 * 24 * 3600:  # 7 days
                    with open(data_file, 'r', encoding='utf-8') as f:
                        documents = json.load(f)
                    
                    return {
                        "status": "success",
                        "message": "Using cached government data",
                        "documents_count": len(documents),
                        "source": "cache"
                    }
            
            # Scrape fresh data
            scraper = VietnameseGovernmentDataSources()
            await scraper.initialize()
            
            try:
                scraped_data = await scraper.scrape_all_sources()
                formatted_docs = scraper.format_documents_for_rag(scraped_data)
                await scraper.save_formatted_documents(formatted_docs)
                
                # Process documents for RAG
                documents = []
                for doc in formatted_docs:
                    processed_content = self._preprocess_vietnamese_text(doc["content"])
                    chunks = self.text_splitter.split_text(processed_content)
                    
                    for i, chunk in enumerate(chunks):
                        rag_doc = Document(
                            page_content=chunk,
                            metadata={
                                "source": doc["url"],
                                "chunk_id": i,
                                "title": doc["title"],
                                "document_number": doc["document_number"],
                                "date": doc["date"],
                                "source_type": "government_website",
                                "government_source": doc["metadata"]["government_source"],
                                "category": doc["category"],
                                "language": "vietnamese",
                                "scraped_at": doc["metadata"]["scraped_at"]
                            }
                        )
                        documents.append(rag_doc)
                
                # Add to vector database
                await self._add_documents_to_db(documents)
                
                return {
                    "status": "success",
                    "message": "Government data processed successfully",
                    "documents_count": len(formatted_docs),
                    "chunks_processed": len(documents),
                    "source": "fresh_scrape"
                }
                
            finally:
                await scraper.close()
                
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error processing government data: {str(e)}"
            }
    
    def _validate_vietnamese_legal_document(self, text: str) -> Dict[str, Any]:
        """Validate Vietnamese legal document"""
        result = {
            "is_valid": False,
            "errors": [],
            "warnings": [],
            "document_type": None,
            "government_body": None,
            "issue_date": None,
            "document_number": None
        }
        
        # Check for Vietnamese characters
        vietnamese_chars = re.search(r'[àáâãèéêìíòóôõùúýäëïöüçÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚÝÄËÏÖÜÇ]', text)
        if not vietnamese_chars:
            result["errors"].append("No Vietnamese characters found")
        
        # Check for legal document type
        text_lower = text.lower()
        found_type = None
        for doc_type in self.legal_patterns["document_types"]:
            if doc_type in text_lower:
                found_type = doc_type
                break
        
        if not found_type:
            result["errors"].append("No legal document type identified")
        else:
            result["document_type"] = found_type
        
        # Check for government body
        found_body = None
        for body in self.legal_patterns["government_bodies"]:
            if body in text_lower:
                found_body = body
                break
        
        if found_body:
            result["government_body"] = found_body
        else:
            result["warnings"].append("No government body identified")
        
        # Extract document number
        number_patterns = [
            r'(?:sô?\s*)?(\d+/\d{4})',
            r'(?:nghê?\s*dê?nh\s*)?(\d+/\d{4})',
            r'(?:luâ?t\s*)?(\d+/\d{4})',
            r'(?:thông\s*tu?\s*)?(\d+/\d{4})',
            r'(\d+/\d{4}/[A-Z]+)',
            r'(\d+/\d{4}/ND-CP)',
            r'(\d+/\d{4}/QH13)'
        ]
        
        for pattern in number_patterns:
            match = re.search(pattern, text)
            if match:
                result["document_number"] = match.group(1)
                break
        
        # Extract issue date
        date_pattern = r'(?:ngày\s+)?(\d{1,2})\s*(?:tháng\s+)?(\d{1,2})\s*(?:nãm\s+)?(\d{4})'
        date_match = re.search(date_pattern, text)
        if date_match:
            day, month, year = date_match.groups()
            result["issue_date"] = f"{day.zfill(2)}/{month.zfill(2)}/{year}"
        
        # Final validation
        if len(result["errors"]) == 0:
            result["is_valid"] = True
        
        return result
    
    def _preprocess_vietnamese_text(self, text: str) -> str:
        """Preprocess Vietnamese text for better processing"""
        # Normalize whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Fix common Vietnamese encoding issues
        text = text.replace('?', 'à').replace('?', 'á').replace('?', 'â')
        text = text.replace('?', 'è').replace('?', 'é').replace('?', 'ê')
        text = text.replace('?', 'ì').replace('?', 'í')
        text = text.replace('?', 'ò').replace('?', 'ó').replace('?', 'ô')
        text = text.replace('?', 'ù').replace('?', 'ú').replace('?', 'ý')
        
        # Add section markers for better chunking
        text = re.sub(r'(diêu\s+\d+)', r'\n\1', text, flags=re.IGNORECASE)
        text = re.sub(r'(khoân\s+\d+)', r'\n\1', text, flags=re.IGNORECASE)
        text = re.sub(r'(mû?c\s+\d+)', r'\n\1', text, flags=re.IGNORECASE)
        text = re.sub(r'(chuong\s+\d+)', r'\n\1', text, flags=re.IGNORECASE)
        
        return text.strip()
    
    async def _extract_pdf_text(self, file_path: str) -> str:
        """Extract text from PDF file with Vietnamese support"""
        text = ""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        except Exception as e:
            logger.error(f"Error extracting PDF text: {e}")
        
        return text
    
    async def _add_documents_to_db(self, documents: List[Document]) -> None:
        """Add documents to ChromaDB with Vietnamese embeddings"""
        texts = [doc.page_content for doc in documents]
        metadatas = [doc.metadata for doc in documents]
        ids = [f"{doc.metadata['source']}_chunk_{doc.metadata['chunk_id']}" for doc in documents]
        
        # Generate embeddings using Ollama
        embeddings = []
        for text in texts:
            try:
                response = ollama.embeddings(model='nomic-embed-text', prompt=text)
                embeddings.append(response['embedding'])
            except Exception as e:
                logger.error(f"Error generating embedding: {e}")
                # Use zero embedding as fallback
                embeddings.append([0.0] * 768)
        
        # Add to collection
        self.collection.add(
            embeddings=embeddings,
            documents=texts,
            metadatas=metadatas,
            ids=ids
        )
    
    async def query_legal_question(self, question: str, max_results: int = 5) -> Dict[str, Any]:
        """Query Vietnamese legal knowledge base"""
        try:
            # Preprocess question
            processed_question = self._preprocess_vietnamese_text(question)
            
            # Generate embedding for question
            try:
                question_embedding = ollama.embeddings(
                    model='nomic-embed-text', 
                    prompt=processed_question
                )['embedding']
            except Exception as e:
                logger.error(f"Error generating question embedding: {e}")
                return {
                    "status": "error",
                    "message": "Error processing question"
                }
            
            # Search for relevant documents
            results = self.collection.query(
                query_embeddings=[question_embedding],
                n_results=max_results,
                include=["documents", "metadatas", "distances"]
            )
            
            # Build context from retrieved documents
            context_parts = []
            sources = []
            
            for i, (doc, metadata, distance) in enumerate(zip(
                results['documents'][0], 
                results['metadatas'][0], 
                results['distances'][0]
            )):
                context_parts.append(f"Nguôn {i+1}: {doc}")
                
                source_info = {
                    "title": metadata.get('title', 'Không có tiêuêu?'),
                    "source": metadata.get('source', 'Không rõ'),
                    "source_type": metadata.get('source_type', 'Không rõ'),
                    "relevance": 1 - distance,
                    "document_number": metadata.get('document_number', ''),
                    "date": metadata.get('date', ''),
                    "government_body": metadata.get('government_body', '')
                }
                sources.append(source_info)
            
            context = "\n\n".join(context_parts)
            
            # Generate response using Ollama with Vietnamese prompt
            prompt = f"""Bân là chuyên gia pháp luâ?t Viê?t Nam. Dûa trên các tài liê?u pháp luâ?t Viê?t Nam sau dây, vui lòng trâ? lôi câu hôi sau bâng Tiê?ng Viê?t môt cách rõ ràng, chính xác và dê hiêu.

NGUÔN TÀI LIÊ?U PHÁP LUÂ?T:
{context}

CÂU HÔ?I:
{question}

YÊU CÂ?U:
1. Trâ? lôi bâng Tiê?ng Viê?t chuân
2. Dùng ngôn ngû? pháp lý chính xác nhung dê hiêu
3. Trích dâ?n các diêu/khoân liên quan nêu có
4. Nêu rõ nguôn tài liê?u tham chiê?u
5. Nêu các truong hôi liên quan nêu câ?n

TRÂ? LÔI:"""
            
            try:
                response = ollama.generate(
                    model='llama2',  # or 'mistral' for better Vietnamese
                    prompt=prompt
                )
                
                answer = response['response']
                
                return {
                    "status": "success",
                    "answer": answer,
                    "sources": sources,
                    "context_used": len(context_parts),
                    "question": question
                }
                
            except Exception as e:
                logger.error(f"Error generating response: {e}")
                return {
                    "status": "error",
                    "message": "Error generating legal response"
                }
                
        except Exception as e:
            logger.error(f"Error querying legal question: {e}")
            return {
                "status": "error",
                "message": f"Error processing legal question: {str(e)}"
            }
    
    async def get_document_statistics(self) -> Dict[str, Any]:
        """Get statistics about indexed documents"""
        try:
            # Get collection info
            collection_info = self.collection.get(include=["metadatas"])
            
            # Analyze sources
            source_types = {}
            government_sources = {}
            document_types = {}
            
            for metadata in collection_info['metadatas']:
                source_type = metadata.get('source_type', 'unknown')
                source_types[source_type] = source_types.get(source_type, 0) + 1
                
                if source_type == 'government_website':
                    gov_source = metadata.get('government_source', 'unknown')
                    government_sources[gov_source] = government_sources.get(gov_source, 0) + 1
                
                doc_type = metadata.get('document_type', 'unknown')
                document_types[doc_type] = document_types.get(doc_type, 0) + 1
            
            return {
                "status": "success",
                "total_documents": len(collection_info['metadatas']),
                "source_types": source_types,
                "government_sources": government_sources,
                "document_types": document_types,
                "last_updated": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error getting statistics: {str(e)}"
            }
    
    async def search_documents_by_metadata(self, filters: Dict[str, Any]) -> Dict[str, Any]:
        """Search documents by metadata filters"""
        try:
            # Get all documents
            all_docs = self.collection.get(include=["documents", "metadatas"])
            
            # Filter documents based on criteria
            filtered_docs = []
            
            for doc, metadata in zip(all_docs['documents'], all_docs['metadatas']):
                match = True
                
                for key, value in filters.items():
                    if key in metadata:
                        if isinstance(value, str):
                            if value.lower() not in str(metadata[key]).lower():
                                match = False
                                break
                        elif isinstance(value, list):
                            if metadata[key] not in value:
                                match = False
                                break
                        else:
                            if metadata[key] != value:
                                match = False
                                break
                    else:
                        match = False
                        break
                
                if match:
                    filtered_docs.append({
                        "content": doc,
                        "metadata": metadata
                    })
            
            return {
                "status": "success",
                "documents": filtered_docs,
                "total_found": len(filtered_docs),
                "filters_applied": filters
            }
            
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error searching documents: {str(e)}"
            }

# Enhanced main function for integration
async def main():
    """Main function for enhanced RAG engine"""
    engine = EnhancedLegalRAGEngine()
    
    try:
        # Process government data
        print("Processing Vietnamese government data...")
        gov_result = await engine.process_government_data()
        print(f"Government data result: {gov_result}")
        
        # Get statistics
        stats = await engine.get_document_statistics()
        print(f"Document statistics: {stats}")
        
        # Example query
        question = "Quy trình xin phép xây nhà dân dâng Quân Thû Ðûc?"
        result = await engine.query_legal_question(question)
        print(f"Query result: {result}")
        
    except Exception as e:
        logger.error(f"Error in main execution: {e}")

if __name__ == "__main__":
    asyncio.run(main())
