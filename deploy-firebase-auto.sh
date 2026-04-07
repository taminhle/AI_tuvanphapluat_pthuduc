#!/bin/bash

# Firebase Auto-Deployment Script (Non-Interactive)
# AI Legal Consultation System - Phùòng Thù Ðùc

echo "=== AI Legal Consultation System - Firebase Deployment ==="
echo "UBND Phùòng Thù Ðùc - Quân 9 - TP.HCM"
echo ""

# Check if Firebase CLI is installed
if ! command -v firebase &> /dev/null; then
    echo "Error: Firebase CLI not installed"
    echo "Please run: npm install -g firebase-tools"
    exit 1
fi

# Check if already logged in
echo "Checking Firebase authentication..."
if ! firebase login:list | grep -q "taminhle"; then
    echo "Error: Not logged in to Firebase"
    echo "Please run: firebase login"
    echo "Then: firebase login:ci for token"
    exit 1
fi

# Initialize Firebase project
echo "Initializing Firebase project..."
if [ ! -f "firebase.json" ]; then
    firebase init hosting --project=ai-legal-consultation-pthuduc --default
fi

# Create frontend directory structure
echo "Setting up frontend structure..."
mkdir -p frontend/styles
mkdir -p frontend/frontend

# Copy necessary files to frontend
echo "Copying files for deployment..."
cp styles/typescript.css frontend/styles/
cp frontend/typescript-app-fixed.tsx frontend/frontend/
cp frontend/index.html frontend/

# Copy static assets
echo "Copying static assets..."
cp -r storage frontend/ 2>/dev/null || true
cp demo_frontend.html frontend/index.html 2>/dev/null || true

# Deploy to Firebase
echo "Deploying to Firebase Hosting..."
firebase deploy --project=ai-legal-consultation-pthuduc

echo ""
echo "=== Deployment Complete ==="
echo "Your app is now available at:"
echo "https://ai-legal-consultation-pthuduc.web.app"
echo "or"
echo "https://ai-legal-consultation-pthuduc.firebaseapp.com"
echo ""
echo "Features deployed:"
echo "- Vietnamese Legal Q&A System"
echo "- Times New Roman font compliance (Nghê? dê?nh 30)"
echo "- UBND Phùòng Thù Ðùc branding"
echo "- Firebase Hosting (Free tier)"
echo "- Global CDN access"
echo ""
echo "Next steps:"
echo "1. Visit the live URL above"
echo "2. Test the chat functionality"
echo "3. Share the link with stakeholders"
