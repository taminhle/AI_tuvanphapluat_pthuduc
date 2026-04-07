# Hê Thô?ng Tâ Vâ?n Pháp Luâ?t AI cho Phû?ng Thû Ðûc, Quân 9, TP.HCM

## Tông Quan

Hê thô?ng tu vâ?n pháp luâ?t s? du?ng AI vôi MC ao (D-ID) cho Phû?ng Thû Ðûc, Quân 9, TP.HCM, chay local CPU vôi RAG (Retrieval-Augmented Generation) dê ba?o mâ?t dâ? liê?u.

## Kiên Trúc Hê Thô?ng

```
AI_tuvanphapluat_pthuduc/
|
|-- backend_api/                 # Server Python (FastAPI + MCP)
|   |-- main.py                  # API chính
|   |-- core/                    # Các "Skill" AI
|   |   |-- rag_engine.py        # Tra cuu luât (LangChain + ChromaDB)
|   |   |-- tts_engine.py        # Tao gioi noi (GPT-SoVITS)
|   |   `-- mc_animator.py       # Diên hoat MC (LivePortrait)
|   `-- storage/                # Luu tru dâ? liê?u
|       |-- pdf_laws/            # Van ban luât do Admin tai lên
|       |-- vector_index/        # Database tri thuc ma hoa
|       `-- mc_outputs/          # Video MC tra loi (.mp4)
|
|-- admin_dashboard/             # Trang quan tri (React + Vite)
|   |-- src/
|   |   |-- components/          # Giao diên upload, bâng biêu
|   |   |-- pages/              # Quan ly file luât, xem bao cao
|   |   `-- services/           # Ket noi API
|   `-- package.json
|
|-- mobile_app_citizen/          # App cho nguoi dân (Flutter)
|   |-- lib/
|   |   |-- chat_screen.dart     # Giao diên chat co MC
|   |   |-- video_widget.dart    # Phat video MC
|   |   `-- api_service.dart     # Giao tiep server
|   `-- pubspec.yaml
|
|-- skills/                      # Module AI chuyên biêt
|   |-- legal-rag/              # Khu vuc tra cuu luât
|   |   `-- rag_engine.py       # RAG engine cho tài liê?u pháp luâ?t
|   `-- mc-generator/           # Khu vuc tao MC
|       `-- mc_generator.py    # Ket noi D-ID API
|
|-- resources/                   # Tài nguyên hê thô?ng
|   `-- style-guides/           # Chuân UI/UX
|       `-- ui-standards.md    # Thiêt kê giao diên
|
|-- scripts/                     # Scripts tu dông
|   `-- validate.js             # Kiem tra PDF tu dông
|
|-- mcp_server.py               # MCP Server cho local processing
|
`-- .github/workflows/          # CI/CD tu dông
    `-- ci-cd.yml              # GitHub Actions
```

## Tính Nang Chính

### 1. RAG Engine (skills/legal-rag/)
- **Xu ly PDF**: Dô.c và phân tích tài liê?u pháp luâ?t
- **Vector Database**: Luu trû embedding vôi ChromaDB
- **Local LLM**: S? du?ng Ollama cho ba?o mâ?t
- **Vietnamese Support**: Tôi uu cho Tiê?ng Viê?t

### 2. MC Generator (skills/mc-generator/)
- **D-ID Integration**: Ket noi API D-ID cho MC ao
- **Custom Avatars**: Cho phép tai lên avatar riêng
- **Voice Synthesis**: Gioi nói Tiê?ng Viê?t
- **Video Processing**: Xuât video MP4 cao câp

### 3. Admin Panel (React)
- **Upload Center**: Kéo thâ file PDF
- **Document Management**: Quan ly tài liê?u pháp luâ?t
- **MC Configuration**: Cau hinh avatar và API
- **Government UI**: Giao diên theo nhãn diên chính quyên

### 4. Mobile App (Flutter)
- **Chat Interface**: Giao diên hôi thoai thân thiên
- **MC Display**: 40% màn hình cho MC ao
- **Video Playback**: Phat video MC môt muôt
- **Elderly Friendly**: Chuôi to, rõ ràng cho nguoi cao tuôi

## Cai Dat

### Yêu Cau Hê Thô?ng

**Backend:**
- Python 3.9+
- Node.js 18+
- Ollama (Local LLM)
- ChromaDB

**Frontend:**
- React 18+
- Flutter 3.10+
- Node.js 18+

**Optional:**
- D-ID API Key
- GPU cho AI processing

### Cai Dat Backend

```bash
# Cai dat Python dependencies
cd backend_api
pip install -r requirements.txt

# Cai dat Ollama
curl -fsSL https://ollama.ai/install.sh | sh
ollama pull llama2
ollama pull nomic-embed-text

# Khoi dong MCP server
python mcp_server.py
```

### Cai Dat Admin Panel

```bash
# Cai dat dependencies
cd admin_dashboard
npm install

# Khoi dong development server
npm start
```

### Cai Dat Mobile App

```bash
# Cai dat Flutter
cd mobile_app_citizen
flutter pub get

# Chay trên emulator
flutter run
```

## Cau Hinh

### 1. Environment Variables

```bash
# Backend
export DID_API_KEY="your-d-id-api-key"
export OLLAMA_BASE_URL="http://localhost:11434"
export CHROMA_DB_PATH="./storage/vector_index"

# Frontend
export REACT_APP_API_BASE_URL="http://localhost:8000"
export REACT_APP_DID_API_URL="https://api.d-id.com"
```

### 2. D-ID API Configuration

1. Lây API key tai: https://studio.d-id.com/
2. Cau hinh trong Admin Panel
3. Test ket noi

### 3. Ollama Models

```bash
# Tai models
ollama pull llama2          # Cho generation
ollama pull nomic-embed-text # Cho embedding

# Test models
ollama run llama2 "Hello, how are you?"
```

## Su Dung

### 1. Admin Workflow

1. **Tai Lên Tài Liê?u**:
   - Truy cap Admin Panel
   - Kéo thâ file PDF vào Upload Center
   - Hê thô?ng tu dông kiem tra và xu ly

2. **Quan Ly MC**:
   - Tai lên avatar MC
   - Cau hinh API key
   - Test generation

3. **Monitor**:
   - Xem danh sách tài liê?u
   - Kiêm tra usage statistics
   - Manage errors

### 2. Citizen Workflow

1. **Cai Dat App**:
   - Download APK hoac tu Play Store
   - Install và open app

2. **Dat Câu Hôi**:
   - Gõ câu hôi pháp luâ?t
   - MC ao tra loi bâng video
   - Xem text và video response

3. **Features**:
   - Lich su hôi thoai
   - Favorite responses
   - Share functionality

## Security

### 1. Data Protection
- Local processing cho sensitive data
- No cloud storage cho legal documents
- Encrypted API communications

### 2. Access Control
- Admin authentication
- API rate limiting
- Input validation

### 3. Compliance
- GDPR compliance
- Vietnamese data protection laws
- Government security standards

## Deployment

### 1. Local Deployment

```bash
# Start all services
python mcp_server.py &
cd admin_dashboard && npm start &
cd mobile_app_citizen && flutter run &
```

### 2. Production Deployment

**Admin Panel (Vercel):**
```bash
cd admin_dashboard
vercel --prod
```

**Backend (Local Server):**
- Deploy on government servers
- Configure firewall
- Set up monitoring

**Mobile App (Play Store):**
- Build release APK
- Submit to store
- Manage updates

## Monitoring

### 1. Logs
```bash
# Backend logs
tail -f backend_api/logs/app.log

# MCP server logs
tail -f mcp_server.log
```

### 2. Metrics
- API response times
- Document processing status
- MC generation success rate
- User engagement metrics

### 3. Alerts
- System downtime
- API failures
- Storage limits
- Security events

## Troubleshooting

### 1. Common Issues

**PDF Processing Failed:**
- Check file size (<50MB)
- Verify PDF format
- Run validation script

**MC Generation Failed:**
- Check D-ID API key
- Verify internet connection
- Check credit balance

**Mobile App Connection:**
- Verify API endpoint
- Check network connectivity
- Restart app

### 2. Debug Commands

```bash
# Validate PDF
node scripts/validate.js path/to/file.pdf

# Test RAG engine
python -c "from skills.legal_rag.rag_engine import LegalRAGEngine; print('OK')"

# Test MC generator
python -c "from skills.mc_generator.mc_generator import MCGenerator; print('OK')"
```

## Maintenance

### 1. Regular Tasks
- Update legal documents
- Monitor API usage
- Backup vector database
- Update models

### 2. Updates
- Update dependencies
- Security patches
- Model improvements
- UI enhancements

## Support

### 1. Documentation
- API documentation: `/api/docs`
- User manual: `docs/user-guide.md`
- Admin guide: `docs/admin-guide.md`

### 2. Contact
- Technical support: tech@pthuduc.gov.vn
- Admin support: admin@pthuduc.gov.vn
- Emergency: hotline@pthuduc.gov.vn

## License

Apache License 2.0 - See LICENSE file for details.

## Contributing

1. Fork repository
2. Create feature branch
3. Submit pull request
4. Code review and merge

---

**Phiên ban: 1.0.0**  
**Ngày phat hành: 7/4/2026**  
**Don vi phát triên: UBND Phû?ng Thû Ðûc**
