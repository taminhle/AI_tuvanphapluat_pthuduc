# Google Cloud Platform Deployment Instructions
# AI Legal Consultation System - Phùòng Thù Ðùc

## Quick Deployment Options

### Option 1: Google Cloud App Engine (Recommended)
**Cost**: Free tier available, then ~$5-20/month
**Setup Time**: 10-15 minutes
**URL**: https://your-project-id.appspot.com

#### Steps:
1. **Install Google Cloud SDK**
   ```bash
   # Download from: https://cloud.google.com/sdk/docs/install
   # Or use Chocolatey: choco install gcloudsdk
   ```

2. **Login and Setup**
   ```bash
   gcloud auth login
   gcloud config set project your-project-id
   ```

3. **Deploy with Script**
   ```bash
   # Run the deployment script
   bash deploy-gcp.sh
   ```

### Option 2: Google Cloud Run (Serverless)
**Cost**: Pay per use, ~$0.000024 per request
**Setup Time**: 15-20 minutes
**URL**: Custom URL provided

#### Steps:
1. **Containerize the app**
   ```bash
   # Create Dockerfile
   FROM python:3.9-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   CMD ["python", "simple_api_server.py"]
   ```

2. **Deploy to Cloud Run**
   ```bash
   gcloud run deploy ai-legal-consultation --source .
   ```

### Option 3: Firebase Hosting (Static)
**Cost**: Free
**Setup Time**: 5-10 minutes
**URL**: https://your-project.firebaseapp.com

#### Steps:
1. **Install Firebase CLI**
   ```bash
   npm install -g firebase-tools
   ```

2. **Initialize Firebase**
   ```bash
   firebase init
   firebase deploy
   ```

## Deployment Files Created

### app.yaml
- Google Cloud App Engine configuration
- Python 3.9 runtime
- Auto-scaling settings
- Vietnamese compliance variables

### deploy-gcp.sh
- Automated deployment script
- API enabling
- Project setup
- Health checks

### requirements-gcp.txt
- Minimal dependencies for cloud deployment
- FastAPI and Uvicorn
- Static file serving

## Features Deployed

### Vietnamese Legal Q&A System
- Times New Roman font compliance (Nghê? dê?nh 30)
- UBND Phùòng Thù Ðùc branding
- Government data sources
- Vietnamese character encoding

### Technical Features
- FastAPI backend
- Static file serving
- Auto-scaling
- HTTPS security
- Health monitoring

## Cost Estimates

### App Engine (Free Tier)
- **Free**: 28 instance-hours/day
- **After free**: ~$0.05/hour
- **Storage**: 5GB free
- **Network**: 1GB free/day

### Cloud Run
- **Free**: 2 million requests/month
- **After free**: $0.40 per million requests
- **Compute**: $0.000024 per vCPU-second

### Firebase Hosting
- **Free**: 10GB storage
- **Free**: 360MB/day transfer
- **After free**: $0.026/GB storage, $0.15/GB transfer

## Quick Start Commands

### For App Engine (Recommended)
```bash
# 1. Install gcloud SDK
# 2. Login
gcloud auth login

# 3. Set project
gcloud config set project your-project-id

# 4. Deploy
bash deploy-gcp.sh
```

### For Cloud Run
```bash
# 1. Build and deploy
gcloud builds submit --tag gcr.io/PROJECT_ID/ai-legal-consultation
gcloud run deploy --image gcr.io/PROJECT_ID/ai-legal-consultation --platform managed
```

### For Firebase
```bash
# 1. Install and login
npm install -g firebase-tools
firebase login

# 2. Initialize and deploy
firebase init
firebase deploy
```

## Post-Deployment

### Test Your Deployment
1. **Health Check**: `https://your-url/health`
2. **Main App**: `https://your-url/`
3. **API Docs**: `https://your-url/docs`

### Monitor Performance
- Google Cloud Console
- Firebase Console (if using Firebase)
- Application logs

### Custom Domain Setup
1. Verify domain ownership
2. Add DNS records
3. Enable SSL (automatic)

## Vietnamese Compliance

All deployments include:
- **Times New Roman font** per Nghê? dê?nh 30
- **UTF-8 encoding** for Vietnamese characters
- **Government branding** for UBND Phùòng Thù Ðùc
- **Legal document processing** capabilities

**Choose App Engine for easiest deployment with full backend functionality!**
