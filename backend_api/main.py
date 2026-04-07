from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import uvicorn
import os
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Import core modules
from core.rag_engine import RAGEngine
from core.tts_engine import TTSEngine
from core.mc_animator import MCAnimator

app = FastAPI(
    title="AI Legal Consultation API",
    description="API for AI Legal Consultation System - Thủ Đức District",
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

# Static files
app.mount("/static", StaticFiles(directory="storage"), name="static")

# Initialize engines
rag_engine = RAGEngine()
tts_engine = TTSEngine()
mc_animator = MCAnimator()

@app.get("/")
async def root():
    return {"message": "AI Legal Consultation API - Thủ Đức District"}

@app.post("/upload-law-document")
async def upload_law_document(file: UploadFile = File(...)):
    """Upload legal document for processing"""
    try:
        # Save file to storage
        file_path = Path("storage/pdf_laws") / file.filename
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        # Process document with RAG engine
        result = await rag_engine.process_document(str(file_path))
        
        return {"status": "success", "message": "Document processed", "result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ask-question")
async def ask_question(question: str):
    """Ask legal question and get AI response"""
    try:
        # Initialize engines if needed
        await rag_engine.initialize()
        
        # Get response from RAG engine
        response = await rag_engine.query(question)
        
        # Convert to speech
        audio_path = await tts_engine.text_to_speech(response)
        
        # Generate MC animation
        video_path = await mc_animator.generate_animation(response, audio_path)
        
        return {
            "text_response": response,
            "audio_url": f"/static/mc_outputs/{os.path.basename(audio_path)}",
            "video_url": f"/static/mc_outputs/{os.path.basename(video_path)}"
        }
    except Exception as e:
        logger.error(f"Error in ask_question: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
