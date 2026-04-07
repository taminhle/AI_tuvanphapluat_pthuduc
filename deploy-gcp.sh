#!/bin/bash

# Google Cloud Platform Deployment Script
# AI Legal Consultation System - Phùòng Thù Ðùc

echo "=== AI Legal Consultation System - Google Cloud Deployment ==="
echo "UBND Phùòng Thù Ðùc - Quân 9 - TP.HCM"
echo ""

# Check if gcloud is installed
if ! command -v gcloud &> /dev/null; then
    echo "Error: Google Cloud SDK (gcloud) not found"
    echo "Please install from: https://cloud.google.com/sdk/docs/install"
    exit 1
fi

# Check if user is logged in
echo "Checking Google Cloud authentication..."
if ! gcloud auth list --filter=status:ACTIVE --format="value(account)" | grep -q "@"; then
    echo "Please login to Google Cloud:"
    echo "gcloud auth login"
    echo "gcloud config set project [PROJECT_ID]"
    exit 1
fi

# Set project (you'll need to change this)
PROJECT_ID="ai-legal-consultation-system"
echo "Setting project to: $PROJECT_ID"
gcloud config set project $PROJECT_ID

# Enable required APIs
echo "Enabling required Google Cloud APIs..."
gcloud services enable appengine.googleapis.com
gcloud services enable cloudbuild.googleapis.com

# Create app.yaml if it doesn't exist
if [ ! -f "app.yaml" ]; then
    echo "Creating app.yaml..."
    cat > app.yaml << EOF
runtime: python39
entrypoint: simple_api_server

env_variables:
  PYTHON_VERSION: "3.9"
  FONT_FAMILY: "Times New Roman"
  GOVERNMENT_UNIT: "UBND Phùòng Thù Ðùc"
  COMPLIANCE_STANDARD: "Nghê? dê?nh 30"

automatic_scaling:
  min_instances: 1
  max_instances: 10
  target_cpu_utilization: 0.75

resources:
  cpu: 1
  memory_gb: 0.5
  disk_size_gb: 10

handlers:
  - url: /static
    static_dir: storage
    secure: always
  - url: /styles
    static_dir: styles
    secure: always
  - url: /frontend
    static_dir: frontend
    secure: always
  - url: /.*
    script: auto
    secure: always
EOF
fi

# Create requirements.txt for GCP
echo "Creating requirements.txt for Google Cloud..."
cat > requirements.txt << EOF
fastapi==0.104.0
uvicorn[standard]==0.24.0
python-multipart==0.0.6
jinja2==3.1.2
aiofiles==23.2.1
EOF

# Deploy to Google Cloud
echo "Deploying to Google Cloud App Engine..."
gcloud app deploy --project=$PROJECT_ID

echo ""
echo "=== Deployment Complete ==="
echo "Your app will be available at: https://$PROJECT_ID.appspot.com"
echo "Or at your custom domain if configured"
echo ""
echo "Next steps:"
echo "1. Visit https://console.cloud.google.com/appengine"
echo "2. Monitor your deployment"
echo "3. Test the application"
echo ""
echo "Features deployed:"
echo "- Vietnamese Legal Q&A System"
echo "- Times New Roman font compliance (Nghê? dê?nh 30)"
echo "- UBND Phùòng Thù Ðùc branding"
echo "- Government data sources integration"
