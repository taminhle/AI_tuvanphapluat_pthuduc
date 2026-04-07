# Vercel Deployment Instructions
# AI Legal Consultation System - Phùòng Thù Ðùc

## Quick Setup (5 minutes)

### Option 1: Automatic Deployment (Easiest)
1. **Visit Vercel**: https://vercel.com
2. **Click "New Project"**
3. **Import GitHub Repository**: 
   - Repository: `taminhle/AI_tuvanphapluat_pthuduc`
   - Framework: `Other`
   - Root Directory: `frontend`
4. **Deploy**: Click "Deploy"

### Option 2: Manual Deployment with CLI
```bash
# 1. Install Vercel CLI
npm install -g vercel

# 2. Login to Vercel
vercel login

# 3. Deploy
vercel --prod
```

## Vercel Configuration Created

### vercel.json
- **Version 2** configuration
- **Static build** for HTML/CSS/JS
- **Routing rules** for frontend
- **Caching headers** for performance
- **Environment variables** for Vietnamese compliance

### Environment Variables
- `GOVERNMENT_UNIT`: "UBND Phùòng Thù Ðùc"
- `COMPLIANCE_STANDARD`: "Nghê? dê?nh 30"
- `FONT_FAMILY`: "Times New Roman"
- `VIETNAMESE_ENCODING`: "UTF-8"

## Expected URL After Deployment
**https://ai-legal-consultation-pthuduc.vercel.app**

## Vercel Benefits

### Performance
- **Global CDN**: Fast loading worldwide
- **Edge caching**: Optimized delivery
- **Automatic HTTPS**: Secure connections
- **Zero downtime**: Instant deployments

### Features
- **Free tier**: Generous limits
- **Custom domains**: Easy setup
- **Analytics**: Built-in monitoring
- **Preview deployments**: Testing branches

## Deployment Steps (Manual)

### Step 1: Install CLI
```bash
npm install -g vercel
```

### Step 2: Login
```bash
vercel login
```
This will open browser for authentication.

### Step 3: Configure Project
```bash
vercel link
```

### Step 4: Deploy
```bash
vercel --prod
```

## Alternative: GitHub Integration (Recommended)

### Automatic Deployment
1. Connect GitHub to Vercel
2. Select repository: `taminhle/AI_tuvanphapluat_pthuduc`
3. Configure settings:
   - Framework: `Other`
   - Root Directory: `frontend`
   - Build Command: (empty for static)
   - Output Directory: (empty for static)
4. Deploy automatically on push

### Continuous Deployment
- **Automatic updates** on git push
- **Preview URLs** for pull requests
- **Rollback** capabilities
- **Environment management**

## Troubleshooting

### Common Issues

#### "Build failed"
- Ensure `frontend/index.html` exists
- Check file paths in vercel.json
- Verify static file structure

#### "404 errors"
- Check routing rules in vercel.json
- Verify file locations
- Ensure correct root directory

#### "Font not loading"
- Times New Roman is system font (should work)
- Check CSS font-family declarations
- Verify Vietnamese character encoding

## Performance Optimization

### Caching Strategy
- Static assets: 1 year cache
- HTML: No cache (revalidate)
- Images: Optimized automatically

### Global Distribution
- **Edge locations**: 30+ worldwide
- **Automatic compression**: Gzip/Brotli
- **Image optimization**: WebP conversion

## Cost Information

### Free Tier (Generous)
- **Bandwidth**: 100GB/month
- **Function invocations**: 100k/month
- **Builds**: Unlimited
- **Team members**: 1

### Pro Tier ($20/month)
- **Bandwidth**: 1TB/month
- **Function invocations**: 1M/month
- **Advanced features**: Analytics, etc.

## Next Steps After Deployment

1. **Test the application** thoroughly
2. **Monitor performance** in Vercel dashboard
3. **Set up custom domain** if needed
4. **Enable analytics** for usage tracking
5. **Configure preview deployments** for testing

## Comparison with Other Platforms

| Feature | Vercel | GitHub Pages | Firebase |
|---------|--------|--------------|----------|
| **Global CDN** | Yes | Limited | Yes |
| **Custom Domain** | Free | Free | Free |
| **Analytics** | Built-in | Basic | Available |
| **Preview Deployments** | Yes | No | No |
| **Edge Functions** | Yes | No | Yes |
| **Free Tier** | Generous | Basic | Good |

**Vercel provides the best performance and developer experience for static sites!**

## Repository Integration

All code is available at:
https://github.com/taminhle/AI_tuvanphapluat_pthuduc

The Vercel configuration is already set up in the repository with:
- `vercel.json` configuration file
- `deploy-vercel.sh` deployment script
- Frontend optimized for static hosting

**Deploy to Vercel for the best performance and global reach!**
