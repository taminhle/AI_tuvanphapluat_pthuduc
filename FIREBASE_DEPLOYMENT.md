# Firebase Deployment Instructions
# AI Legal Consultation System - Phùòng Thù Ðùc

## Quick Setup (5 minutes)

### Step 1: Install Firebase CLI
```bash
npm install -g firebase-tools
```

### Step 2: Login to Firebase
```bash
firebase login
```
This will open a browser window for authentication.

### Step 3: Deploy to Firebase
```bash
# Run the deployment script
bash deploy-firebase-auto.sh
```

## Manual Deployment Steps

### 1. Initialize Firebase Project
```bash
firebase init hosting --project=ai-legal-consultation-pthuduc
```

### 2. Setup Project Structure
```bash
mkdir -p frontend/styles
mkdir -p frontend/frontend
```

### 3. Copy Files
```bash
# Copy styles and scripts
cp styles/typescript.css frontend/styles/
cp frontend/typescript-app-fixed.tsx frontend/frontend/
cp frontend/index.html frontend/

# Copy static assets
cp -r storage frontend/
cp demo_frontend.html frontend/index.html
```

### 4. Deploy
```bash
firebase deploy --project=ai-legal-consultation-pthuduc
```

## Live URLs After Deployment

Once deployed, your app will be available at:
- **Primary**: https://ai-legal-consultation-pthuduc.web.app
- **Secondary**: https://ai-legal-consultation-pthuduc.firebaseapp.com

## Features Available

### Vietnamese Legal Q&A System
- Times New Roman font compliance (Nghê? dê?nh 30)
- UBND Phùòng Thù Ðùc branding
- Vietnamese character encoding
- Government data sources integration

### Technical Features
- Firebase Hosting (Free tier)
- Global CDN access
- HTTPS security
- Auto-scaling
- Static file serving

## Testing the Deployment

### 1. Visit the Live URL
Open https://ai-legal-consultation-pthuduc.web.app in your browser

### 2. Test Chat Functionality
1. Type a legal question: "Quy trình xin phép xây nhà?"
2. Click "Gûi" to see MC response
3. Test different legal topics

### 3. Verify Compliance
- Check Times New Roman font
- Verify Vietnamese characters display correctly
- Confirm UBND Phùòng Thù Ðùc branding

## Troubleshooting

### Common Issues

#### "Not logged in to Firebase"
```bash
firebase login
```
Then retry deployment.

#### "Project not found"
Ensure you're using the correct project ID: `ai-legal-consultation-pthuduc`

#### "File not found"
Check that all required files are copied to the frontend directory:
- `frontend/index.html`
- `frontend/styles/typescript.css`
- `frontend/frontend/typescript-app-fixed.tsx`

## Cost Information

### Firebase Hosting (Free Tier)
- **Storage**: 10GB free
- **Bandwidth**: 360MB/day free
- **SSL**: Free
- **CDN**: Free

### Paid Tier (if needed)
- **Storage**: $0.026/GB/month
- **Bandwidth**: $0.15/GB

## Next Steps After Deployment

1. **Test the application** thoroughly
2. **Share the URL** with stakeholders
3. **Monitor performance** in Firebase Console
4. **Set up custom domain** if needed
5. **Enable Analytics** for usage tracking

## Project Repository

All code is available at:
https://github.com/taminhle/AI_tuvanphapluat_pthuduc

## Support

For Firebase issues:
- Firebase Console: https://console.firebase.google.com
- Firebase Documentation: https://firebase.google.com/docs

For application issues:
- Check the GitHub repository
- Review the deployment logs
- Test locally first

**Your AI Legal Consultation System will be live and accessible globally within minutes!**
