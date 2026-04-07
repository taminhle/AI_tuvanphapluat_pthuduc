"""
Legal RAG Engine - AI Legal Consultation System
Handles legal document retrieval and question answering using Ollama (Local LLM)
"""

import os
import json
import asyncio
from pathlib import Path
from typing import List, Dict, Any
import chromadb
from chromadb.config import Settings
import ollama
import PyPDF2
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OllamaEmbeddings
from langchain.vectorstores import Chroma
from langchain.schema import Document

class LegalRAGEngine:
    """RAG Engine for Legal Document Processing"""
    
    def __init__(self):
        self.vector_db_path = "storage/vector_index"
        self.pdf_laws_path = "storage/pdf_laws"
        self.client = chromadb.PersistentClient(path=self.vector_db_path)
        self.collection_name = "legal_documents"
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len
        )
        
        # Initialize collection
        try:
            self.collection = self.client.get_collection(name=self.collection_name)
        except:
            self.collection = self.client.create_collection(
                name=self.collection_name,
                metadata={"hnsw:space": "cosine"}
            )
    
    async def process_document(self, file_path: str) -> Dict[str, Any]:
        """Process and index a legal document"""
        try:
            # Extract text from PDF
            text_content = await self._extract_pdf_text(file_path)
            
            # Split into chunks
            chunks = self.text_splitter.split_text(text_content)
            
            # Generate embeddings and store
            documents = []
            for i, chunk in enumerate(chunks):
                doc = Document(
                    page_content=chunk,
                    metadata={
                        "source": Path(file_path).name,
                        "chunk_id": i,
                        "page": i // 3  # Approximate page number
                    }
                )
                documents.append(doc)
            
            # Add to vector database
            await self._add_documents_to_db(documents)
            
            return {
                "status": "success",
                "message": f"Document processed successfully",
                "chunks_processed": len(chunks),
                "document_name": Path(file_path).name
            }
            
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error processing document: {str(e)}"
            }
    
    async def _extract_pdf_text(self, file_path: str) -> str:
        """Extract text from PDF file"""
        text = ""
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
        return text
    
    async def _add_documents_to_db(self, documents: List[Document]) -> None:
        """Add documents to ChromaDB"""
        texts = [doc.page_content for doc in documents]
        metadatas = [doc.metadata for doc in documents]
        ids = [f"{doc.metadata['source']}_chunk_{doc.metadata['chunk_id']}" for doc in documents]
        
        # Generate embeddings using Ollama
        embeddings = []
        for text in texts:
            response = ollama.embeddings(model='nomic-embed-text', prompt=text)
            embeddings.append(response['embedding'])
        
        # Add to collection
        self.collection.add(
            embeddings=embeddings,
            documents=texts,
            metadatas=metadatas,
            ids=ids
        )
    
    async def query(self, question: str) -> str:
        """Query the legal knowledge base"""
        try:
            # Generate embedding for question
            question_embedding = ollama.embeddings(
                model='nomic-embed-text', 
                prompt=question
            )['embedding']
            
            # Search for relevant documents
            results = self.collection.query(
                query_embeddings=[question_embedding],
                n_results=3,
                include=["documents", "metadatas"]
            )
            
            # Build context from retrieved documents
            context = "\n\n".join(results['documents'][0])
            
            # Generate response using Ollama
            prompt = f"""Based on the following Vietnamese legal documents, please answer the question. 
            Provide a clear, accurate, and helpful response in Vietnamese.

            Context:
            {context}

            Question: {question}

            Answer:"""
            
            response = ollama.generate(
                model='llama2',  # or 'mistral' for better Vietnamese support
                prompt=prompt
            )
            
            return response['response']
            
        except Exception as e:
            return f"Xin lõi, có lõi khi truy vâ'n: {str(e)}"
    
    async def get_document_list(self) -> List[str]:
        """Get list of indexed documents"""
        try:
            results = self.collection.get(include=["metadatas"])
            documents = set()
            for metadata in results['metadatas']:
                documents.add(metadata['source'])
            return sorted(list(documents))
        except:
            return []
    
    async def delete_document(self, document_name: str) -> Dict[str, Any]:
        """Delete a document from the knowledge base"""
        try:
            # Get all document IDs for the specified document
            results = self.collection.get(include=["metadatas"])
            ids_to_delete = []
            
            for i, metadata in enumerate(results['metadatas']):
                if metadata['source'] == document_name:
                    ids_to_delete.append(results['ids'][i])
            
            # Delete from collection
            if ids_to_delete:
                self.collection.delete(ids=ids_to_delete)
                return {
                    "status": "success",
                    "message": f"Document {document_name} deleted successfully"
                }
            else:
                return {
                    "status": "error",
                    "message": f"Document {document_name} not found"
                }
                
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error deleting document: {str(e)}"
            }
