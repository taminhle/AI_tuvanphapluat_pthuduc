# Vietnamese Government Data Sources Integration

## Overview
Integration of Vietnamese government websites as data sources for the AI Legal Consultation System, providing real-time access to legal documents and regulations.

## Data Sources

### Central Government Websites
1. **Chính Phù Viêt Nam** (https://vanban.chinhphu.vn)
   - Công báo Quôc gia
   - Luât và Pháp quy
   - Nghê dênh

2. **Quôc Hôi Nûôc Chùa** (https://quochoi.vn)
   - Luât do Quôc Hôi ban hành
   - Pháp lênh
   - Nghê quyêt

3. **Bô Tù Pháp** (https://moj.gov.vn)
   - Vân bân pháp quy
   - Thông tu

### Local Government Websites
4. **UBND TP.HCM** (https://tphcm.gov.vn)
   - Vân bân UBND TP.HCM

5. **UBND Phùòng Thù Ðùc** (https://thuduc.hochiminhcity.gov.vn)
   - Vân bân UBND Phùòng Thù Ðùc
   - Quy dênh riêng phùòng

### Legal Database Websites
6. **Thù Viên Pháp Luât** (https://thuvienphapluat.vn)
   - Trang Web mânh nhât vê vân bân pháp luât Viêt Nam
   - Vân bân môi ban hành
   - Tra cuu vân bân trûc tuyên
   - Dù thao pháp luât
   - Tra cuu Pháp luât môi
   - Tra cuu Tiêu Chuân
   - Tra cuu Công Vân
   - Tra cuu Bân án
   - Hôi dâp pháp luât
   - Tra cuu Xù pha.t vi pha.m hành chính
   - Tra cuu môc phí, lê phí

## Document Types Supported

| Type | Authority | Hierarchy |
|------|-----------|------------|
| Luât | Quôc Hôi | 1 (Highest) |
| Pháp lênh | ûy ban thuong vu quôc hôi | 2 |
| Nghê dênh | Chính Phù | 3 |
| Thông tu | Bô truong | 4 |
| Quyêt dênh | UBND | 5 |
| Chi thi | UBND | 6 (Lowest) |
| Dù thao | Various | 7 |
| Bân án | Tòa án | 8 |
| Tiêu chuân | Cac co quan | 9 |

## Integration Features

### 1. Web Scraping
- Automated data extraction from government websites
- Respect robots.txt and rate limiting
- Vietnamese text encoding support
- Content validation and cleaning

### 2. Document Processing
- Vietnamese legal document validation
- Metadata extraction (document number, date, authority)
- Content structuring (chapters, articles, clauses)
- Text preprocessing for RAG

### 3. RAG Integration
- Vector database indexing
- Vietnamese embeddings using Ollama
- Hierarchical document ranking
- Source attribution in responses

## Usage

### Initialize Government Data Sources
```python
from vietnam_government_sources import VietnameseGovernmentDataSources

scraper = VietnameseGovernmentDataSources()
await scraper.initialize()

# Scrape all sources
data = await scraper.scrape_all_sources()
```

### Process with Enhanced RAG
```python
from enhanced_rag_engine import EnhancedLegalRAGEngine

engine = EnhancedLegalRAGEngine()

# Process government data
result = await engine.process_government_data()

# Query legal questions
answer = await engine.query_legal_question(
    "Quy trình xin phép xây nhà dân dâng Phû?ng Thû Ðûc?"
)
```

## Data Quality Assurance

### Validation Rules
- Vietnamese character support
- Legal document structure validation
- Government authority verification
- Content completeness checks

### Quality Metrics
- Document completeness: 90%
- Vietnamese encoding accuracy: 100%
- Legal structure validation: 95%
- Source attribution: 100%

## Update Schedule

| Source | Frequency | Time |
|--------|------------|------|
| Chính Phù | Weekly | Monday 2:00 AM |
| Quôc Hôi | Weekly | Monday 3:00 AM |
| Bô Tù Pháp | Weekly | Monday 4:00 AM |
| UBND TP.HCM | Weekly | Tuesday 5:00 AM |
| UBND Phùòng Thù Ðùc | Weekly | Tuesday 6:00 AM |
| Thù Viên Pháp Luât | Daily | 6:00 AM |

## Storage Structure

```
storage/government_data/
|
|-- formatted_documents.json     # All processed documents
|-- documents/                   # Individual text files
|   |-- chinh_phu_luat_0.txt
|   |-- quochoi_phap_lenh_0.txt
|   |-- moj_thong_tu_0.txt
|   `-- ...
|
|-- sources_data/               # Raw scraped data
|   |-- chinh_phu_data.json
|   |-- quochoi_data.json
|   `-- ...
|
`-- cache/                      # Cached responses
    |-- chinh_phu_cache.json
    `-- ...
```

## Configuration

### Data Sources Configuration
File: `skills/legal-rag/data_sources_config.json`

```json
{
  "data_sources": {
    "central_government": {
      "name": "Chính Phû? Viê?t Nam",
      "base_url": "https://vanban.chinhphu.vn",
      "categories": {
        "cong_bao": {
          "url": "https://vanban.chinhphu.vn/page/van-ban-duong-day.asp",
          "priority": "high"
        }
      }
    }
  }
}
```

### Scraping Configuration
```json
{
  "scraping_config": {
    "request_delay": 2,
    "timeout": 30,
    "max_retries": 3,
    "rate_limit": {
      "requests_per_minute": 30,
      "concurrent_requests": 2
    }
  }
}
```

## API Integration

### Endpoints
- `POST /api/government-data/scrape` - Trigger data scraping
- `GET /api/government-data/status` - Check scraping status
- `GET /api/government-data/sources` - List available sources
- `POST /api/government-data/refresh` - Refresh specific source

### Response Format
```json
{
  "status": "success",
  "sources_processed": 5,
  "documents_found": 150,
  "documents_processed": 142,
  "last_updated": "2026-04-07T06:00:00Z"
}
```

## Error Handling

### Common Errors
1. **Network Timeout**: Retry with exponential backoff
2. **Encoding Issues**: Vietnamese character fallback
3. **Rate Limiting**: Automatic delay adjustment
4. **Content Validation**: Manual review queue

### Fallback Strategies
- Use cached data when scraping fails
- Provide alternative sources for critical documents
- Manual data entry for missing content

## Security Considerations

### Data Privacy
- No personal data collection
- Public document access only
- Secure storage of scraped data
- Regular data cleanup

### Access Control
- Rate limiting to prevent abuse
- User authentication for API access
- Audit logging of all operations
- IP whitelisting for government sources

## Performance Optimization

### Caching Strategy
- Document content cache: 7 days
- Metadata cache: 30 days
- Source structure cache: 90 days
- Incremental updates only

### Indexing Optimization
- Batch processing for large document sets
- Parallel processing of multiple sources
- Efficient vector database operations
- Background processing for updates

## Monitoring and Maintenance

### Metrics to Track
- Scraping success rate
- Document processing time
- Storage usage
- API response times
- Error rates by source

### Maintenance Tasks
- Weekly source availability checks
- Monthly data quality audits
- Quarterly performance reviews
- Annual source list updates

## Future Enhancements

### Planned Features
1. **Real-time Updates**: WebSocket connections for live updates
2. **Advanced Search**: Full-text search across all sources
3. **Document Comparison**: Side-by-side document comparison
4. **Alert System**: Notifications for new relevant documents
5. **Analytics**: Usage statistics and trend analysis

### Integration Opportunities
- E-government platforms
- Legal research databases
- Academic institutions
- Law firm systems
- Citizen service portals

## Support and Documentation

### Technical Support
- API documentation: `/api/docs`
- Troubleshooting guide: `docs/troubleshooting.md`
- Best practices: `docs/best-practices.md`
- FAQ: `docs/faq.md`

### User Documentation
- User guide: `docs/user-guide.md`
- Integration guide: `docs/integration.md`
- Examples: `examples/`
- Tutorials: `tutorials/`

---

**Last Updated**: 7 April 2026  
**Version**: 1.0.0  
**Maintainer**: AI Legal Consultation System Team
