#!/bin/bash

# Vercel Deployment Script
# AI Legal Consultation System - Phùòng Thù Ðùc

echo "=== AI Legal Consultation System - Vercel Deployment ==="
echo "UBND Phùòng Thù Ðùc - Quân 9 - TP.HCM"
echo ""

# Check if Vercel CLI is installed
if ! command -n vercel &> /dev/null; then
    echo "Installing Vercel CLI..."
    npm install -g vercel
fi

# Check if user is logged in
echo "Checking Vercel authentication..."
if ! vercel whoami &> /dev/null; then
    echo "Please login to Vercel:"
    vercel login
fi

# Create vercel.json if it doesn't exist
if [ ! -f "vercel.json" ]; then
    echo "Creating vercel.json..."
    cat > vercel.json << EOF
{
  "version": 2,
  "name": "ai-legal-consultation-pthuduc",
  "builds": [
    {
      "src": "frontend/index.html",
      "use": "@vercel/static"
    }
  ],
  "routes": [
    {
      "src": "/",
      "dest": "/frontend/index.html"
    },
    {
      "src": "/(.*)",
      "dest": "/frontend/$1"
    }
  ],
  "headers": [
    {
      "source": "/(.*)",
      "headers": [
        {
          "key": "Cache-Control",
          "value": "public, max-age=31536000, immutable"
        }
      ]
    },
    {
      "source": "/index.html",
      "headers": [
        {
          "key": "Cache-Control",
          "value": "public, max-age=0, must-revalidate"
        }
      ]
    }
  ],
  "env": {
    "GOVERNMENT_UNIT": "UBND Phùòng Thù Ðùc",
    "COMPLIANCE_STANDARD": "Nghê? dê?nh 30",
    "FONT_FAMILY": "Times New Roman",
    "VIETNAMESE_ENCODING": "UTF-8"
  }
}
EOF
fi

# Deploy to Vercel
echo "Deploying to Vercel..."
vercel --prod

echo ""
echo "=== Deployment Complete ==="
echo "Your app is now available at:"
echo "https://ai-legal-consultation-pthuduc.vercel.app"
echo ""
echo "Features deployed:"
echo "- Vietnamese Legal Q&A System"
echo "- Times New Roman font compliance (Nghê? dê?nh 30)"
echo "- UBND Phùòng Thù Ðùc branding"
echo "- Vercel global CDN"
echo "- Automatic HTTPS"
echo "- Edge caching"
echo ""
echo "Next steps:"
echo "1. Visit the live URL above"
echo "2. Test the chat functionality"
echo "3. Monitor performance in Vercel dashboard"
echo "4. Share the link with stakeholders"
