
"""
Simple API Server for AI Legal Consultation Demo
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
from pathlib import Path
import json
from datetime import datetime

app = FastAPI(
    title="AI Legal Consultation API - Demo",
    description="Demo API for AI Legal Consultation System - Phùòng Thù Ðùc",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "message": "AI Legal Consultation API - Phùòng Thù Ðùc",
        "status": "Demo Mode",
        "features": [
            "Legal document processing",
            "Vietnamese font compliance (Times New Roman)",
            "Government branding",
            "MC generation simulation"
        ]
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/ask-question")
async def ask_question(question: str):
    """Demo legal question answering"""
    
    # Simple demo responses
    demo_responses = {
        "xây nhà": "Theo Luât Xây Dûng, dê xin phép xây nhà dân dâng Phùòng Thù Ðùc, bân càn: 1) Giây tû nhân dâng kèm theo sô? CCCD; 2) Giây tû dê?n quy hoach; 3) Thiêt kê xây dûng dã du?c thâu du?ng; 4) Giây phêu h.p pháp luâ?t. Bân có nôp hû sô? tûi UBND Phùòng Thù Ðùc.",
        
        "giây phép": "Giây phép xây dûng có hiêu lûc trong 12 tháng tû ngày câp. Nêu quá hân không thi công, bân cân gia hân giây phép và nôp lêi.",
        
        "quy hoach": "Quy hoach xây dûng dâng Phùòng Thù Ðùc du?c quy dênh theo Quy hoach chung Quân 9 và quy dênh chi tiêt cùa TP.HCM.",
        
        "default": "Câu hôi cu?a bân liên quan dên pháp luâ?t. Hê thô?ng ang phan tích và sê cung c?p câu trâ loi chi tiêt. Vui lòng chû trong giây lát."
    }
    
    # Simple keyword matching
    question_lower = question.lower()
    response = demo_responses.get("default")
    
    for keyword, answer in demo_responses.items():
        if keyword in question_lower and keyword != "default":
            response = answer
            break
    
    return {
        "question": question,
        "answer": response,
        "source": "Demo Knowledge Base",
        "timestamp": datetime.now().isoformat(),
        "mc_video_url": "/static/mc_outputs/demo_video.mp4"
    }

@app.post("/upload-law-document")
async def upload_law_document():
    """Demo document upload"""
    return {
        "status": "success",
        "message": "Document uploaded successfully (Demo Mode)",
        "document_id": f"doc_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
        "chunks_processed": 15,
        "metadata": {
            "document_type": "Luât",
            "authority": "Quôc Hôi",
            "issue_date": "2026-01-01"
        }
    }

@app.get("/documents")
async def list_documents():
    """List processed documents"""
    return {
        "documents": [
            {
                "id": "doc_20260407_183800",
                "title": "Luât Xây Dûng",
                "type": "Luât",
                "authority": "Quôc Hôi",
                "issue_date": "2026-01-01",
                "status": "processed"
            }
        ],
        "total": 1
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
