"""
Simple Demo Deployment for AI Legal Consultation System
Minimal deployment without complex dependencies
"""

import os
import sys
import subprocess
import time
import logging
from pathlib import Path
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def create_simple_demo():
    """Create a simple demo without complex dependencies"""
    
    print("="*60)
    print("AI LEGAL CONSULTATION SYSTEM - SIMPLE DEMO")
    print("="*60)
    
    # Create storage directories
    storage_dirs = [
        "storage/pdf_laws",
        "storage/vector_index", 
        "storage/government_data",
        "storage/mc_outputs"
    ]
    
    for dir_path in storage_dirs:
        full_path = Path(dir_path)
        full_path.mkdir(parents=True, exist_ok=True)
        print(f"Created: {dir_path}")
    
    # Create sample legal document
    sample_doc = """
LUÂT XÂY DÛNG

CÔNG HÒA XÃ HÔI CHÚ NGHIA VIÊT NAM
Ðôc lâp - Tû do - Hành phúc

*Luât này quy dênh vê xây dûng; quy hoach xây dûng; quân lây xây dûng; kinh doanh xây dûng; chât lûâng xây dûng công trình; an toàn lao dông, an toàn trong xây dûng; và quân lý nhà nûôc vê xây dûng.*

**Diêu 1: Phâm vi áp dûng**

1. Luât này áp dûng dên các hoat dông xây dûng mói, sûa chûa, bô dî?ng công trình; các hoat dông quan lý nhà nûôc trong xây dûng trên lãnh thû? Viêt Nam.

2. Các công trình xây dûng dâng quy dênh trong Luât này bao gôm:
   a) Công trình xây dûng nhà û riêng;
   b) Công trình xây dûng nhà û chung;
   c) Công trình công công;
   d) Công trình công nghiê?p;
   d) Công trình nông nghiê?p;
   e) Công trình giao thông;
   g) Công trình thu?y;
   h) Công trình khác.

**Diêu 2: Nguyên tâc xây dûng**

1. Xây dûng phâi tuân thu quy hoach xây dûng, quy dênh chi tiêt quy hoach xây dûng dã du?c thâu du?ng.
2. Xây dûng phâi tuân thu các tiêu chuân, quy chuân k thuât xây dûng, tiêu chuân áp dûng công trình xây dûng.
3. Xây dûng phâi dû?ng an toàn, bû? vû? môi trû?ng, phù h.p vôi quy hoach, quy dênh.

---
UBND Phùòng Thù Ðùc, Quân 9, TP.HCM
Ngày 7 tháng 4 nâm 2026
    """
    
    with open("storage/pdf_laws/sample_law.txt", "w", encoding="utf-8") as f:
        f.write(sample_doc)
    print("Created sample legal document")
    
    # Create simple API server
    api_code = '''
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
'''
    
    with open("simple_api_server.py", "w", encoding="utf-8") as f:
        f.write(api_code)
    print("Created simple API server")
    
    # Create simple React app
    react_app_code = '''
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hê Thô?ng Tâ Vâ?n Pháp Luâ?t AI - Phùòng Thù Ðùc</title>
    <style>
        * {
            font-family: "Times New Roman", Times, serif;
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            background-color: #f5f5f5;
            color: #424242;
        }
        
        .header {
            background-color: #C41E3A;
            color: white;
            padding: 20px;
            text-align: center;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        
        .container {
            max-width: 800px;
            margin: 20px auto;
            padding: 20px;
            background: white;
            border-radius: 8px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }
        
        .section {
            margin-bottom: 30px;
        }
        
        .section h2 {
            color: #1A237E;
            margin-bottom: 15px;
            font-size: 20px;
        }
        
        .chat-container {
            border: 1px solid #ddd;
            border-radius: 8px;
            height: 300px;
            overflow-y: auto;
            padding: 15px;
            background: #fafafa;
        }
        
        .message {
            margin-bottom: 15px;
            padding: 10px;
            border-radius: 8px;
        }
        
        .user-message {
            background: #e3f2fd;
            text-align: right;
        }
        
        .bot-message {
            background: #f3e5f5;
        }
        
        .input-group {
            display: flex;
            gap: 10px;
            margin-top: 15px;
        }
        
        .input-group input {
            flex: 1;
            padding: 12px;
            border: 1px solid #ddd;
            border-radius: 4px;
            font-size: 16px;
        }
        
        .input-group button {
            padding: 12px 24px;
            background: #C41E3A;
            color: white;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            font-size: 16px;
        }
        
        .input-group button:hover {
            background: #A0172A;
        }
        
        .status {
            margin-top: 10px;
            padding: 10px;
            background: #e8f5e8;
            border-radius: 4px;
            text-align: center;
        }
        
        .features {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }
        
        .feature-card {
            padding: 15px;
            border: 1px solid #ddd;
            border-radius: 8px;
            text-align: center;
        }
        
        .feature-card h3 {
            color: #1A237E;
            margin-bottom: 10px;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>Hê Thô?ng Tâ Vâ?n Pháp Luâ?t AI</h1>
        <p>Phùòng Thù Ðùc - Quân 9 - TP.HCM</p>
    </div>
    
    <div class="container">
        <div class="section">
            <h2>Chat Tâ Vâ?n Pháp Luâ?t</h2>
            <div class="chat-container" id="chatContainer">
                <div class="message bot-message">
                    <strong>MC Pháp Lý:</strong> Xin chào! Tôi là MC pháp lý cùa hê thô?ng. Tôi có thê giúp gì cho quý dân?
                </div>
            </div>
            <div class="input-group">
                <input type="text" id="questionInput" placeholder="Nhâp câu hôi pháp luâât..." />
                <button onclick="askQuestion()">Gûi</button>
            </div>
            <div class="status" id="status">
                Hê thô?ng sãn sàng - Demo Mode
            </div>
        </div>
        
        <div class="section">
            <h2>Tính Nang Hê Thô?ng</h2>
            <div class="features">
                <div class="feature-card">
                    <h3>?? Xû lý Vân Bân</h3>
                    <p>Hô trû? các loai vân bân pháp luâ?t Tiê?ng Viê?t</p>
                </div>
                <div class="feature-card">
                    <h3>?? Font Chuân</h3>
                    <p>Times New Roman theo Nghê? dê?nh 30</p>
                </div>
                <div class="feature-card">
                    <h3>?? MC Ao</h3>
                    <p>Tao video MC pha?n hôi câu hôi</p>
                </div>
                <div class="feature-card">
                    <h3>?? Thông Tin</h3>
                    <p>Truy xuât tû? các nguôn pháp luâ?t uy tín</p>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        async function askQuestion() {
            const input = document.getElementById('questionInput');
            const question = input.value.trim();
            
            if (!question) return;
            
            const chatContainer = document.getElementById('chatContainer');
            const status = document.getElementById('status');
            
            // Add user message
            const userMsg = document.createElement('div');
            userMsg.className = 'message user-message';
            userMsg.innerHTML = `<strong>Quý Dân:</strong> ${question}`;
            chatContainer.appendChild(userMsg);
            
            // Update status
            status.textContent = 'MC ang phan hôi...';
            status.style.background = '#fff3cd';
            
            try {
                const response = await fetch('/ask-question', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({question: question})
                });
                
                const data = await response.json();
                
                // Add bot response
                const botMsg = document.createElement('div');
                botMsg.className = 'message bot-message';
                botMsg.innerHTML = `<strong>MC Pháp Lý:</strong> ${data.answer}`;
                chatContainer.appendChild(botMsg);
                
                // Update status
                status.textContent = 'Hê thô?ng sãn sàng';
                status.style.background = '#e8f5e8';
                
                // Clear input
                input.value = '';
                
                // Scroll to bottom
                chatContainer.scrollTop = chatContainer.scrollHeight;
                
            } catch (error) {
                status.textContent = 'Lôi kêt nôi - Demo Mode';
                status.style.background = '#f8d7da';
                
                // Add error message
                const errorMsg = document.createElement('div');
                errorMsg.className = 'message bot-message';
                errorMsg.innerHTML = `<strong>MC Pháp Lý:</strong> Xin lôi, có lôi kêt nôi. Trong demo mode, tôi có thê trâ lôi các câu hôi vê xây dûng, giây phép, quy hoach.';
                chatContainer.appendChild(errorMsg);
            }
        }
        
        // Handle Enter key
        document.getElementById('questionInput').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                askQuestion();
            }
        });
    </script>
</body>
</html>
'''
    
    with open("demo_frontend.html", "w", encoding="utf-8") as f:
        f.write(react_app_code)
    print("Created demo frontend")
    
    print("\n" + "="*60)
    print("DEMO SETUP COMPLETE!")
    print("="*60)
    print("\nTo run the demo:")
    print("1. Python API Server: python simple_api_server.py")
    print("2. Open browser: http://localhost:8000")
    print("3. Or open frontend: demo_frontend.html")
    print("\nDemo Features:")
    print("- Vietnamese legal Q&A")
    print("- Times New Roman font compliance")
    print("- Government branding")
    print("- Simple chat interface")
    print("- No complex dependencies required")

if __name__ == "__main__":
    create_simple_demo()
