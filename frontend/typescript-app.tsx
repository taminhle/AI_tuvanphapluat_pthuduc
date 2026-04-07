import React, { useState, useEffect } from 'react';
import './typescript.css';

// TypeScript interfaces for AI Legal Consultation System
interface LegalQuestion {
  id: string;
  question: string;
  answer: string;
  timestamp: string;
  source: string;
}

interface DocumentMetadata {
  id: string;
  title: string;
  type: string;
  authority: string;
  issueDate: string;
  status: string;
}

interface ChatMessage {
  id: string;
  type: 'user' | 'bot';
  content: string;
  timestamp: string;
}

interface SystemStatus {
  api: 'healthy' | 'unhealthy';
  database: 'connected' | 'disconnected';
  lastUpdate: string;
}

// TypeScript React Components
const LegalConsultationApp: React.FC = () => {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [currentQuestion, setCurrentQuestion] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [systemStatus, setSystemStatus] = useState<SystemStatus>({
    api: 'healthy',
    database: 'connected',
    lastUpdate: new Date().toISOString()
  });
  const [documents, setDocuments] = useState<DocumentMetadata[]>([]);

  // Initialize chat with welcome message
  useEffect(() => {
    const welcomeMessage: ChatMessage = {
      id: 'welcome',
      type: 'bot',
      content: 'Xin chào! Tôi là MC pháp lý cùa hê thô?ng. Tôi có thê giúp gì cho quý dân?',
      timestamp: new Date().toISOString()
    };
    setMessages([welcomeMessage]);
    
    // Load sample documents
    loadDocuments();
    
    // Check system status
    checkSystemStatus();
  }, []);

  const loadDocuments = async () => {
    try {
      const response = await fetch('/documents');
      const data = await response.json();
      setDocuments(data.documents || []);
    } catch (error) {
      console.error('Error loading documents:', error);
    }
  };

  const checkSystemStatus = async () => {
    try {
      const response = await fetch('/health');
      const data = await response.json();
      setSystemStatus({
        api: 'healthy',
        database: 'connected',
        lastUpdate: data.timestamp || new Date().toISOString()
      });
    } catch (error) {
      setSystemStatus(prev => ({
        ...prev,
        api: 'unhealthy'
      }));
    }
  };

  const askQuestion = async () => {
    if (!currentQuestion.trim()) return;

    const userMessage: ChatMessage = {
      id: `user-${Date.now()}`,
      type: 'user',
      content: currentQuestion,
      timestamp: new Date().toISOString()
    };

    setMessages(prev => [...prev, userMessage]);
    setCurrentQuestion('');
    setIsLoading(true);

    try {
      const response = await fetch('/ask-question', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ question: currentQuestion })
      });

      const data = await response.json();

      const botMessage: ChatMessage = {
        id: `bot-${Date.now()}`,
        type: 'bot',
        content: data.answer || 'Xin lôi, tôi không tìm thây thông tin phù h.p.',
        timestamp: new Date().toISOString()
      };

      setMessages(prev => [...prev, botMessage]);
    } catch (error) {
      const errorMessage: ChatMessage = {
        id: `error-${Date.now()}`,
        type: 'bot',
        content: 'Xin lôi, có lôi kêt nôi. Vui lòng thû lôi sau.',
        timestamp: new Date().toISOString()
      };

      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Enter') {
      askQuestion();
    }
  };

  return (
    <div className="legal-consultation-app">
      <header className="gov-header">
        <h1>Hê Thô?ng Tâ Vâ?n Pháp Luâ?t AI</h1>
        <p className="subtitle">Phùòng Thù Ðùc - Quân 9 - TP.HCM</p>
      </header>

      <div className="container">
        {/* System Status */}
        <div className="status-message status-success">
          Hê thô?ng {systemStatus.api === 'healthy' ? 'sãn sàng' : 'bân'} - 
          Câp nhât: {new Date(systemStatus.lastUpdate).toLocaleTimeString('vi-VN')}
        </div>

        {/* Chat Section */}
        <section className="chat-section">
          <h2>Chat Tâ Vâ?n Pháp Luâ?t</h2>
          <div className="chat-container">
            {messages.map((message) => (
              <div key={message.id} className={`chat-message ${message.type}`}>
                <div className="sender">
                  {message.type === 'user' ? 'Quý Dân' : 'MC Pháp Lý'}
                </div>
                <div className="content">{message.content}</div>
                <div className="timestamp">
                  {new Date(message.timestamp).toLocaleTimeString('vi-VN')}
                </div>
              </div>
            ))}
            {isLoading && (
              <div className="chat-message bot">
                <div className="sender">MC Pháp Lý</div>
                <div className="content">
                  <div className="loading"></div> Ang phan hôi...
                </div>
              </div>
            )}
          </div>
          <div className="input-group">
            <input
              type="text"
              value={currentQuestion}
              onChange={(e) => setCurrentQuestion(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Nhâp câu hôi pháp luâât..."
              disabled={isLoading}
            />
            <button 
              onClick={askQuestion}
              disabled={isLoading || !currentQuestion.trim()}
              className="btn btn-primary"
            >
              {isLoading ? 'Gûi...' : 'Gûi'}
            </button>
          </div>
        </section>

        {/* Features Section */}
        <section className="features-section">
          <h2>Tính Nang Hê Thô?ng</h2>
          <div className="feature-grid">
            <div className="feature-card">
              <div className="icon">??</div>
              <h3>Xû lý Vân Bân</h3>
              <p>Hô trû? các loai vân bân pháp luâ?t Tiê?ng Viê?t</p>
            </div>
            <div className="feature-card">
              <div className="icon">??</div>
              <h3>Font Chuân</h3>
              <p>Times New Roman theo Nghê? dê?nh 30</p>
            </div>
            <div className="feature-card">
              <div className="icon">??</div>
              <h3>MC Ao</h3>
              <p>Tao video MC pha?n hôi câu hôi</p>
            </div>
            <div className="feature-card">
              <div className="icon">??</div>
              <h3>Thông Tin</h3>
              <p>Truy xuât tû? các nguôn pháp luâ?t uy tín</p>
            </div>
          </div>
        </section>

        {/* Documents Section */}
        <section className="documents-section">
          <h2>Vân Bân Pháp Luâ?t</h2>
          <div className="documents-grid">
            {documents.map((doc) => (
              <div key={doc.id} className="gov-card">
                <h3>{doc.title}</h3>
                <p>
                  <strong>Loai:</strong> {doc.type}<br />
                  <strong>Có quan:</strong> {doc.authority}<br />
                  <strong>Ngày:</strong> {new Date(doc.issueDate).toLocaleDateString('vi-VN')}<br />
                  <strong>Trang thái:</strong> 
                  <span className={`status-${doc.status === 'processed' ? 'success' : 'warning'}`}>
                    {doc.status === 'processed' ? 'Dã xû lý' : 'Ang xû lý'}
                  </span>
                </p>
              </div>
            ))}
          </div>
        </section>
      </div>

      <footer className="gov-footer">
        <div className="gov-seal">
          UBND<br />Phùòng<br />Thù Ðùc
        </div>
        <div className="doc-footer">
          <p>Hê Thô?ng Tâ Vâ?n Pháp Luâ?t AI - Phiên ban 1.0.0</p>
          <p className="signature">UBND Phùòng Thù Ðùc</p>
        </div>
      </footer>
    </div>
  );
};

// TypeScript utility functions
const formatVietnameseDate = (date: Date): string => {
  return date.toLocaleDateString('vi-VN', {
    day: '2-digit',
    month: '2-digit',
    year: 'numeric'
  });
};

const validateVietnameseText = (text: string): boolean => {
  // Basic Vietnamese character validation
  const vietnameseRegex = /[àáâãèéêìíòóôõùúýäëïöüÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚÝÄËÏÖÜ]/;
  return vietnameseRegex.test(text);
};

const formatLegalAnswer = (answer: string): string => {
  // Format legal answer with proper Vietnamese punctuation
  return answer
    .replace(/\s+/g, ' ')
    .replace(/([.!?])\s*([a-zàáâãèéêìíòóôõùúýäëïöü])/g, '$1 $2')
    .trim();
};

// TypeScript API service
class LegalConsultationAPI {
  private baseURL: string;

  constructor(baseURL: string = '') {
    this.baseURL = baseURL;
  }

  async askQuestion(question: string): Promise<LegalQuestion> {
    const response = await fetch(`${this.baseURL}/ask-question`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ question })
    });

    if (!response.ok) {
      throw new Error('Failed to ask question');
    }

    return response.json();
  }

  async getDocuments(): Promise<DocumentMetadata[]> {
    const response = await fetch(`${this.baseURL}/documents`);
    
    if (!response.ok) {
      throw new Error('Failed to fetch documents');
    }

    const data = await response.json();
    return data.documents || [];
  }

  async uploadDocument(file: File): Promise<any> {
    const formData = new FormData();
    formData.append('file', file);

    const response = await fetch(`${this.baseURL}/upload-law-document`, {
      method: 'POST',
      body: formData
    });

    if (!response.ok) {
      throw new Error('Failed to upload document');
    }

    return response.json();
  }

  async getHealthStatus(): Promise<SystemStatus> {
    const response = await fetch(`${this.baseURL}/health`);
    
    if (!response.ok) {
      throw new Error('Failed to get health status');
    }

    const data = await response.json();
    return {
      api: 'healthy',
      database: 'connected',
      lastUpdate: data.timestamp || new Date().toISOString()
    };
  }
}

// Export components and utilities
export default LegalConsultationApp;
export { 
  LegalConsultationAPI, 
  formatVietnameseDate, 
  validateVietnameseText, 
  formatLegalAnswer 
};

// TypeScript type exports
export type { 
  LegalQuestion, 
  DocumentMetadata, 
  ChatMessage, 
  SystemStatus 
};
