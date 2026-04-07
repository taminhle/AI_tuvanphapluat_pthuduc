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

// Simple JavaScript implementation without React dependencies
class LegalConsultationApp {
  private messages: ChatMessage[] = [];
  private currentQuestion: string = '';
  private isLoading: boolean = false;
  private systemStatus: SystemStatus = {
    api: 'healthy',
    database: 'connected',
    lastUpdate: new Date().toISOString()
  };
  private documents: DocumentMetadata[] = [];

  constructor() {
    this.initializeApp();
  }

  private initializeApp() {
    // Add welcome message
    this.messages.push({
      id: 'welcome',
      type: 'bot',
      content: 'Xin chào! Tôi là MC pháp lý cùa hê thô?ng. Tôi có thê giúp gì cho quý dân?',
      timestamp: new Date().toISOString()
    });

    // Load sample documents
    this.loadDocuments();
    
    // Check system status
    this.checkSystemStatus();
    
    // Setup event listeners
    this.setupEventListeners();
    
    console.log('AI Legal Consultation App initialized');
  }

  private async loadDocuments() {
    try {
      const response = await fetch('/documents');
      const data = await response.json();
      this.documents = data.documents || [];
      console.log('Documents loaded:', this.documents.length);
    } catch (error) {
      console.error('Error loading documents:', error);
      // Add sample documents for demo
      this.documents = [{
        id: 'doc_20260407_183800',
        title: 'Luât Xây Dûng',
        type: 'Luât',
        authority: 'Quôc Hôi',
        issueDate: '2026-01-01',
        status: 'processed'
      }];
    }
  }

  private async checkSystemStatus() {
    try {
      const response = await fetch('/health');
      const data = await response.json();
      this.systemStatus = {
        api: 'healthy',
        database: 'connected',
        lastUpdate: data.timestamp || new Date().toISOString()
      };
    } catch (error) {
      this.systemStatus = {
        ...this.systemStatus,
        api: 'unhealthy'
      };
      console.error('Health check failed:', error);
    }
  }

  private setupEventListeners() {
    const inputElement = document.getElementById('questionInput') as HTMLInputElement;
    const sendButton = document.getElementById('sendButton') as HTMLButtonElement;
    const chatContainer = document.getElementById('chatContainer');
    
    if (inputElement && sendButton) {
      // Handle Enter key
      inputElement.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
          this.askQuestion();
        }
      });

      // Handle send button
      sendButton.addEventListener('click', () => {
        this.askQuestion();
      });
    }

    // Auto-scroll chat container
    if (chatContainer) {
      const observer = new MutationObserver(() => {
        chatContainer.scrollTop = chatContainer.scrollHeight;
      });
      observer.observe(chatContainer, { childList: true });
    }
  }

  private async askQuestion() {
    const inputElement = document.getElementById('questionInput') as HTMLInputElement;
    
    if (!inputElement || !inputElement.value.trim()) return;

    this.currentQuestion = inputElement.value.trim();
    
    const userMessage: ChatMessage = {
      id: `user-${Date.now()}`,
      type: 'user',
      content: this.currentQuestion,
      timestamp: new Date().toISOString()
    };

    this.messages.push(userMessage);
    this.renderMessages();
    
    inputElement.value = '';
    this.currentQuestion = '';
    this.isLoading = true;
    this.updateSendButton();

    try {
      const response = await fetch('/ask-question', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ question: this.currentQuestion })
      });

      const data = await response.json();

      const botMessage: ChatMessage = {
        id: `bot-${Date.now()}`,
        type: 'bot',
        content: data.answer || 'Xin lôi, tôi không tìm thây thông tin phù h.p.',
        timestamp: new Date().toISOString()
      };

      this.messages.push(botMessage);
      this.renderMessages();
      
    } catch (error) {
      console.error('Error asking question:', error);
      
      const errorMessage: ChatMessage = {
        id: `error-${Date.now()}`,
        type: 'bot',
        content: 'Xin lôi, có lôi kêt nôi. Vui lòng thû lôi sau.',
        timestamp: new Date().toISOString()
      };

      this.messages.push(errorMessage);
      this.renderMessages();
    } finally {
      this.isLoading = false;
      this.updateSendButton();
    }
  }

  private renderMessages() {
    const chatContainer = document.getElementById('chatContainer');
    if (!chatContainer) return;

    chatContainer.innerHTML = '';

    this.messages.forEach((message) => {
      const messageDiv = document.createElement('div');
      messageDiv.className = `chat-message ${message.type}`;
      
      messageDiv.innerHTML = `
        <div class="sender">${message.type === 'user' ? 'Quý Dân' : 'MC Pháp Lý'}</div>
        <div class="content">${message.content}</div>
        <div class="timestamp">${new Date(message.timestamp).toLocaleTimeString('vi-VN')}</div>
      `;
      
      chatContainer.appendChild(messageDiv);
    });

    if (this.isLoading) {
      const loadingDiv = document.createElement('div');
      loadingDiv.className = 'chat-message bot';
      loadingDiv.innerHTML = `
        <div class="sender">MC Pháp Lý</div>
        <div class="content">
          <div class="loading"></div> Ang phan hôi...
        </div>
      `;
      chatContainer.appendChild(loadingDiv);
    }
  }

  private updateSendButton() {
    const sendButton = document.getElementById('sendButton') as HTMLButtonElement;
    const inputElement = document.getElementById('questionInput') as HTMLInputElement;
    
    if (sendButton && inputElement) {
      sendButton.disabled = this.isLoading || !inputElement.value.trim();
      sendButton.textContent = this.isLoading ? 'Gûi...' : 'Gûi';
    }
  }

  private updateStatus() {
    const statusElement = document.getElementById('systemStatus');
    if (statusElement) {
      const isHealthy = this.systemStatus.api === 'healthy';
      statusElement.className = `status-message status-${isHealthy ? 'success' : 'error'}`;
      statusElement.textContent = `Hê thô?ng ${isHealthy ? 'sãn sàng' : 'bân'} - Câp nhât: ${new Date(this.systemStatus.lastUpdate).toLocaleTimeString('vi-VN')}`;
    }
  }

  private renderDocuments() {
    const documentsContainer = document.getElementById('documentsContainer');
    if (!documentsContainer) return;

    documentsContainer.innerHTML = '';

    this.documents.forEach((doc) => {
      const docCard = document.createElement('div');
      docCard.className = 'gov-card';
      
      const isProcessed = doc.status === 'processed';
      
      docCard.innerHTML = `
        <h3>${doc.title}</h3>
        <p>
          <strong>Loai:</strong> ${doc.type}<br />
          <strong>Có quan:</strong> ${doc.authority}<br />
          <strong>Ngày:</strong> ${new Date(doc.issueDate).toLocaleDateString('vi-VN')}<br />
          <strong>Trang thái:</strong> 
          <span class="status-${isProcessed ? 'success' : 'warning'}">
            ${isProcessed ? 'Dã xû lý' : 'Ang xû lý'}
          </span>
        </p>
      `;
      
      documentsContainer.appendChild(docCard);
    });
  }

  // Public methods for external access
  public getStatus() {
    return this.systemStatus;
  }

  public getMessages() {
    return this.messages;
  }

  public getDocuments() {
    return this.documents;
  }
}

// Utility functions
const formatVietnameseDate = (date: Date): string => {
  return date.toLocaleDateString('vi-VN', {
    day: '2-digit',
    month: '2-digit',
    year: 'numeric'
  });
};

const validateVietnameseText = (text: string): boolean => {
  const vietnameseRegex = /[àáâãèéêìíòóôõùúýäëïöüÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚÝÄËÏÖÜ]/;
  return vietnameseRegex.test(text);
};

const formatLegalAnswer = (answer: string): string => {
  return answer
    .replace(/\s+/g, ' ')
    .replace(/([.!?])\s*([a-zàáâãèéêìíòóôõùúýäëïöü])/g, '$1 $2')
    .trim();
};

// API Service class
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

// Initialize app when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
  const app = new LegalConsultationApp();
  
  // Make app available globally for debugging
  (window as any).legalApp = app;
  
  console.log('AI Legal Consultation System loaded successfully');
});

// Export for module usage
export {
  LegalConsultationApp,
  LegalConsultationAPI,
  formatVietnameseDate,
  validateVietnameseText,
  formatLegalAnswer
};

// Type exports
export type {
  LegalQuestion,
  DocumentMetadata,
  ChatMessage,
  SystemStatus
};
