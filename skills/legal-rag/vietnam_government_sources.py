"""
Vietnamese Government Data Sources - Web Scraper and Processor
For AI Legal Consultation System - Quân Thû Ðûc
"""

import asyncio
import aiohttp
import json
import os
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime
import logging
from bs4 import BeautifulSoup
import re
from urllib.parse import urljoin, urlparse
import pdfkit
import PyPDF2

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class VietnameseGovernmentDataSources:
    """Vietnamese Government Website Data Sources Manager"""
    
    def __init__(self):
        self.data_sources = {
            # Central Government Websites
            "chinh_phu": {
                "name": "Chính Phû?",
                "base_url": "https://vanban.chinhphu.vn",
                "description": "Công báo và các vân bân pháp quy",
                "categories": {
                    "cong_bao": {
                        "url": "https://vanban.chinhphu.vn/page/van-ban-duong-day.asp",
                        "description": "Công báo Quôc gia"
                    },
                    "luat": {
                        "url": "https://vanban.chinhphu.vn/page/vbp-don-vi-hanh-phap-chinh-phu-chu-tri-1.asp",
                        "description": "Luâ?t và Nghê? dê?nh"
                    },
                    "nghi_dinh": {
                        "url": "https://vanban.chinhphu.vn/page/vbp-don-vi-hanh-phap-chinh-phu-chu-tri-2.asp",
                        "description": "Nghê? dê?nh"
                    }
                }
            },
            
            # Thu Vien Phap Luat - Comprehensive Legal Database
            "thu_vien_phap_luat": {
                "name": "Thû Viên Pháp Luâ?t",
                "base_url": "https://thuvienphapluat.vn",
                "description": "Trang Web mâ?nh nhâ?t vê vân bân pháp luâ?t Viê?t Nam",
                "categories": {
                    "van_ban_moi": {
                        "url": "https://thuvienphapluat.vn/van-ban-moi",
                        "description": "Vân bân mû?i ban hành"
                    },
                    "tra_cuu_van_ban": {
                        "url": "https://thuvienphapluat.vn/page/tim-van-ban.aspx",
                        "description": "Tra cuu? vân bân trûc tuyên"
                    },
                    "du_thao": {
                        "url": "https://thuvienphapluat.vn/page/tim-van-ban.aspx?status=100",
                        "description": "Tra cuu? dû? thao"
                    },
                    "phap_luat_moi": {
                        "url": "https://thuvienphapluat.vn/tra-cuu-phap-luat-moi.aspx",
                        "description": "Tra cuu? Pháp luâ?t mû?i"
                    },
                    "tieu_chuan": {
                        "url": "https://thuvienphapluat.vn/page/tim-van-ban.aspx?type=39",
                        "description": "Tra cuu? Tiêu Chuân"
                    },
                    "cong_van": {
                        "url": "https://thuvienphapluat.vn/page/tim-van-ban.aspx?type=3",
                        "description": "Tra cuu? Công Vân"
                    },
                    "ban_an": {
                        "url": "https://thuvienphapluat.vn/page/banan.aspx",
                        "description": "Tra cuu? Bân án"
                    },
                    "hoi_dap": {
                        "url": "https://thuvienphapluat.vn/hoi-dap-phap-luat",
                        "description": "Hôi dâ?p pháp luâ?t"
                    },
                    "xu_phat_hanh_chinh": {
                        "url": "https://thuvienphapluat.vn/vphc/home.aspx",
                        "description": "Tra cuu? Xû? pha?t vi pha?m hành chính"
                    },
                    "muc_phi_le_phi": {
                        "url": "https://thuvienphapluat.vn/phi-lephi/tra-cuu.aspx",
                        "description": "Tra cuu? mû?c phí, lê? phí"
                    }
                }
            },
            
            # National Assembly
            "quoc_hoi": {
                "name": "Quân Hôi",
                "base_url": "https://quochoi.vn",
                "description": "Quân Hôi Nû?ô?c Chûa Nghia Xã Hôi Chu Nghia Viê?t Nam",
                "categories": {
                    "luat": {
                        "url": "https://quochoi.vn/vanban-phapluat/Pages/luat.aspx",
                        "description": "Luâ?t do Quân Hôi ban hành"
                    },
                    "phap_lenh": {
                        "url": "https://quochoi.vn/vanban-phapluat/Pages/phap-lenh.aspx",
                        "description": "Pháp lênh"
                    }
                }
            },
            
            # Ministry of Justice
            "bo_tu_phap": {
                "name": "Bô? Tû? Pháp",
                "base_url": "https://moj.gov.vn",
                "description": "Bô? Tû? Pháp - Hê thô?ng pháp luâât Viê?t Nam",
                "categories": {
                    "van_ban": {
                        "url": "https://moj.gov.vn/vbpq",
                        "description": "Vân bân pháp quy"
                    },
                    "thong_tu": {
                        "url": "https://moj.gov.vn/thongtu",
                        "description": "Thông tu?"
                    }
                }
            },
            
            # Ho Chi Minh City Government
            "tp_ho_chi_minh": {
                "name": "UBND TP.HCM",
                "base_url": "https://tphcm.gov.vn",
                "description": "UBND Tha?nh phô? Hô? Chi Minh",
                "categories": {
                    "van_ban": {
                        "url": "https://tphcm.gov.vn/wps/portal/vanban",
                        "description": "Vân bân UBND TP.HCM"
                    }
                }
            },
            
            # Thu Duc Ward Government
            "thu_duc_ward": {
                "name": "UBND Phû?ng Thû Ðûc",
                "base_url": "https://thuduc.hochiminhcity.gov.vn",
                "description": "UBND Phû?ng Thû Ðûc, Quân 9, Tha?nh phô? Hô? Chi Minh",
                "categories": {
                    "van_ban": {
                        "url": "https://thuduc.hochiminhcity.gov.vn/wps/portal/vanban",
                        "description": "Vân bân UBND Phû?ng Thû Ðûc"
                    },
                    "quy_dinh": {
                        "url": "https://thuduc.hochiminhcity.gov.vn/wps/portal/quy-dinh",
                        "description": "Quy dê?nh riêng phû?ng"
                    }
                }
            }
        }
        
        self.output_dir = "storage/government_data"
        self.session = None
        
    async def initialize(self):
        """Initialize HTTP session and output directory"""
        self.session = aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=30),
            headers={
                'User-Agent': 'AI-Legal-Consultation-Bot/1.0'
            }
        )
        
        # Create output directory
        Path(self.output_dir).mkdir(parents=True, exist_ok=True)
        
    async def close(self):
        """Close HTTP session"""
        if self.session:
            await self.session.close()
    
    async def fetch_page(self, url: str) -> Optional[str]:
        """Fetch webpage content"""
        try:
            async with self.session.get(url) as response:
                if response.status == 200:
                    return await response.text()
                else:
                    logger.warning(f"Failed to fetch {url}: {response.status}")
                    return None
        except Exception as e:
            logger.error(f"Error fetching {url}: {e}")
            return None
    
    def parse_van_ban_list(self, html: str, source: str) -> List[Dict[str, Any]]:
        """Parse list of legal documents from HTML"""
        soup = BeautifulSoup(html, 'html.parser')
        documents = []
        
        # Specialized parsing for thuvienphapluat.vn
        if source == "thu_vien_phap_luat":
            documents = self.parse_thu_vien_phap_luat(soup, source)
        else:
            # Common selectors for government websites
            selectors = [
                '.vanban-item',
                '.document-item',
                '.item-vanban',
                'tr[class*="row"]',
                '.list-item a'
            ]
            
            for selector in selectors:
                items = soup.select(selector)
                if items:
                    for item in items:
                        try:
                            link = item.find('a') if item.name != 'a' else item
                            if link and link.get('href'):
                                title = link.get_text(strip=True)
                                url = link.get('href')
                                
                                # Make URL absolute
                                if url.startswith('/'):
                                    base_url = self.data_sources[source]["base_url"]
                                    url = urljoin(base_url, url)
                                
                                # Extract date if available
                                date_element = item.find(['span', 'time', 'td'], class_=re.compile(r'date|ngay'))
                                date = date_element.get_text(strip=True) if date_element else ""
                                
                                # Extract document number if available
                                doc_number = self.extract_document_number(title)
                                
                                documents.append({
                                    "title": title,
                                    "url": url,
                                    "date": date,
                                    "document_number": doc_number,
                                    "source": source,
                                    "category": self.get_category_from_url(url),
                                    "scraped_at": datetime.now().isoformat()
                                })
                        except Exception as e:
                            logger.error(f"Error parsing item: {e}")
                            continue
                    
                    if documents:
                        break
        
        return documents
    
    def parse_thu_vien_phap_luat(self, soup: BeautifulSoup, source: str) -> List[Dict[str, Any]]:
        """Specialized parser for thuvienphapluat.vn"""
        documents = []
        
        # Try different selectors specific to thuvienphapluat.vn
        selectors = [
            '.list-item a',
            '.item a',
            'a[href*="/vanban/"]',
            'a[href*="/page/"]',
            'table tr a',
            '.content a'
        ]
        
        for selector in selectors:
            items = soup.select(selector)
            if items:
                for item in items:
                    try:
                        if item.name == 'a' and item.get('href'):
                            title = item.get_text(strip=True)
                            url = item.get('href')
                            
                            # Filter out non-legal document links
                            if self.is_legal_document_link(title, url):
                                # Make URL absolute
                                if url.startswith('/'):
                                    base_url = self.data_sources[source]["base_url"]
                                    url = urljoin(base_url, url)
                                
                                # Extract metadata from parent elements
                                parent = item.parent
                                date = ""
                                doc_number = ""
                                
                                # Look for date in parent or sibling elements
                                date_elements = parent.find_all(['span', 'td', 'div'], 
                                                            class_=re.compile(r'date|ngay|time', re.I))
                                if date_elements:
                                    date = date_elements[0].get_text(strip=True)
                                
                                # Extract document number
                                doc_number = self.extract_document_number(title)
                                
                                # Determine category from URL
                                category = self.get_thu_vien_category_from_url(url)
                                
                                documents.append({
                                    "title": title,
                                    "url": url,
                                    "date": date,
                                    "document_number": doc_number,
                                    "source": source,
                                    "category": category,
                                    "scraped_at": datetime.now().isoformat()
                                })
                    except Exception as e:
                        logger.error(f"Error parsing thuvienphapluat item: {e}")
                        continue
                
                if documents:
                    break
        
        return documents
    
    def is_legal_document_link(self, title: str, url: str) -> bool:
        """Check if link is for a legal document"""
        legal_keywords = [
            'luâ?t', 'nghê? dê?nh', 'thông tu?', 'quyêt dê?nh',
            'luat', 'nghi dinh', 'thong tu', 'quyet dinh',
            'pháp lênh', 'nghê? quyêt', 'chi thi', 'công vân',
            'phap lenh', 'nghi quyet', 'chi thi', 'cong van'
        ]
        
        title_lower = title.lower()
        url_lower = url.lower()
        
        # Check title for legal keywords
        for keyword in legal_keywords:
            if keyword in title_lower:
                return True
        
        # Check URL patterns
        if any(pattern in url_lower for pattern in ['/vanban/', '/page/', '/law/', '/legal/']):
            return True
        
        return False
    
    def get_thu_vien_category_from_url(self, url: str) -> str:
        """Determine category from thuvienphapluat.vn URL"""
        url_lower = url.lower()
        
        if 'van-ban-moi' in url_lower:
            return 'van_ban_moi'
        elif 'status=100' in url_lower:
            return 'du_thao'
        elif 'type=39' in url_lower:
            return 'tieu_chuan'
        elif 'type=3' in url_lower:
            return 'cong_van'
        elif 'banan' in url_lower:
            return 'ban_an'
        elif 'hoi-dap' in url_lower:
            return 'hoi_dap'
        elif 'vphc' in url_lower:
            return 'xu_phat_hanh_chinh'
        elif 'phi-lephi' in url_lower:
            return 'muc_phi_le_phi'
        else:
            return 'khac'
    
    def extract_document_number(self, title: str) -> str:
        """Extract document number from title"""
        patterns = [
            r'(?:sô?\s*)?(\d+/\d{4})',
            r'(?:nghê?\s*dê?nh\s*)?(\d+/\d{4})',
            r'(?:luâ?t\s*)?(\d+/\d{4})',
            r'(?:thông\s*tu?\s*)?(\d+/\d{4})',
            r'(?:quyêt\s*dê?nh\s*)?(\d+/\d{4})',
            r'(\d+/\d{4}/[A-Z]+)',
            r'(\d+/\d{4}/ND-CP)',
            r'(\d+/\d{4}/QH13)',
            r'(\d+/\d{4}/UBND)'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, title, re.IGNORECASE)
            if match:
                return match.group(1)
        
        return ""
    
    def get_category_from_url(self, url: str) -> str:
        """Determine document category from URL"""
        if "luat" in url.lower():
            return "luat"
        elif "nghi-dinh" in url.lower() or "nghidinh" in url.lower():
            return "nghi_dinh"
        elif "thong-tu" in url.lower() or "thongtu" in url.lower():
            return "thong_tu"
        elif "quyet-dinh" in url.lower() or "quyetdinh" in url.lower():
            return "quyet_dinh"
        elif "cong-bao" in url.lower() or "congbao" in url.lower():
            return "cong_bao"
        else:
            return "khac"
    
    async def fetch_document_content(self, doc_url: str) -> Optional[str]:
        """Fetch full content of a legal document"""
        try:
            html = await self.fetch_page(doc_url)
            if html:
                soup = BeautifulSoup(html, 'html.parser')
                
                # Remove navigation and footer
                for element in soup(['nav', 'footer', 'header', 'aside']):
                    element.decompose()
                
                # Find main content
                content_selectors = [
                    '.content-vanban',
                    '.vanban-content',
                    '#content',
                    '.main-content',
                    '.document-content',
                    'article'
                ]
                
                for selector in content_selectors:
                    content = soup.select_one(selector)
                    if content:
                        return content.get_text(strip=True, separator='\n')
                
                # Fallback to body content
                return soup.get_text(strip=True, separator='\n')
        
        except Exception as e:
            logger.error(f"Error fetching document content from {doc_url}: {e}")
        
        return None
    
    async def scrape_source(self, source_key: str) -> Dict[str, Any]:
        """Scrape all documents from a government source"""
        source = self.data_sources[source_key]
        results = {
            "source": source_key,
            "name": source["name"],
            "scraped_at": datetime.now().isoformat(),
            "categories": {}
        }
        
        for category_key, category in source["categories"].items():
            logger.info(f"Scraping {source_key}/{category_key}")
            
            html = await self.fetch_page(category["url"])
            if html:
                documents = self.parse_van_ban_list(html, source_key)
                
                # Fetch content for first few documents
                for i, doc in enumerate(documents[:5]):  # Limit to 5 for demo
                    content = await self.fetch_document_content(doc["url"])
                    if content:
                        doc["content"] = content
                        doc["word_count"] = len(content.split())
                    else:
                        doc["content"] = ""
                        doc["word_count"] = 0
                
                results["categories"][category_key] = {
                    "name": category["description"],
                    "url": category["url"],
                    "documents": documents,
                    "total_count": len(documents)
                }
        
        return results
    
    async def scrape_all_sources(self) -> Dict[str, Any]:
        """Scrape all government data sources"""
        all_results = {
            "scraped_at": datetime.now().isoformat(),
            "sources": {}
        }
        
        for source_key in self.data_sources.keys():
            try:
                results = await self.scrape_source(source_key)
                all_results["sources"][source_key] = results
                
                # Save individual source results
                source_file = Path(self.output_dir) / f"{source_key}_data.json"
                with open(source_file, 'w', encoding='utf-8') as f:
                    json.dump(results, f, ensure_ascii=False, indent=2)
                
                logger.info(f"Saved {source_key} data to {source_file}")
                
            except Exception as e:
                logger.error(f"Error scraping {source_key}: {e}")
                all_results["sources"][source_key] = {
                    "error": str(e),
                    "scraped_at": datetime.now().isoformat()
                }
        
        # Save combined results
        combined_file = Path(self.output_dir) / "all_sources_data.json"
        with open(combined_file, 'w', encoding='utf-8') as f:
            json.dump(all_results, f, ensure_ascii=False, indent=2)
        
        logger.info(f"Saved combined data to {combined_file}")
        return all_results
    
    def format_documents_for_rag(self, scraped_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Format scraped documents for RAG processing"""
        formatted_docs = []
        
        for source_key, source_data in scraped_data["sources"].items():
            if "error" in source_data:
                continue
                
            for category_key, category_data in source_data["categories"].items():
                for doc in category_data["documents"]:
                    if doc.get("content"):
                        formatted_doc = {
                            "title": doc["title"],
                            "content": doc["content"],
                            "document_number": doc["document_number"],
                            "date": doc["date"],
                            "source": source_key,
                            "category": doc["category"],
                            "url": doc["url"],
                            "metadata": {
                                "government_source": self.data_sources[source_key]["name"],
                                "category_name": category_data["name"],
                                "scraped_at": doc["scraped_at"],
                                "word_count": doc.get("word_count", 0)
                            }
                        }
                        formatted_docs.append(formatted_doc)
        
        return formatted_docs
    
    async def save_formatted_documents(self, formatted_docs: List[Dict[str, Any]]):
        """Save formatted documents for RAG processing"""
        # Save as JSON
        json_file = Path(self.output_dir) / "formatted_documents.json"
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(formatted_docs, f, ensure_ascii=False, indent=2)
        
        # Save as individual text files for easy processing
        docs_dir = Path(self.output_dir) / "documents"
        docs_dir.mkdir(exist_ok=True)
        
        for i, doc in enumerate(formatted_docs):
            filename = f"{doc['source']}_{doc['category']}_{i}.txt"
            filepath = docs_dir / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"Title: {doc['title']}\n")
                f.write(f"Document Number: {doc['document_number']}\n")
                f.write(f"Date: {doc['date']}\n")
                f.write(f"Source: {doc['metadata']['government_source']}\n")
                f.write(f"Category: {doc['metadata']['category_name']}\n")
                f.write(f"URL: {doc['url']}\n")
                f.write("=" * 50 + "\n\n")
                f.write(doc['content'])
        
        logger.info(f"Saved {len(formatted_docs)} formatted documents")
    
    async def generate_data_sources_report(self) -> str:
        """Generate comprehensive data sources report"""
        report = []
        report.append("BÁO CÁO NGUÔN DÂ? LIÊ?U CHÍNH PHU? VIÊ?T NAM")
        report.append("=" * 60)
        report.append(f"Ngày ta?o: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        report.append(f"Tông sô? nguôn: {len(self.data_sources)}")
        report.append("")
        
        for source_key, source in self.data_sources.items():
            report.append(f"## {source['name']}")
            report.append(f"URL: {source['base_url']}")
            report.append(f"Mô ta?: {source['description']}")
            report.append("Danh mu?c:")
            
            for cat_key, cat in source["categories"].items():
                report.append(f"  - {cat['description']}: {cat['url']}")
            
            report.append("")
        
        report_text = "\n".join(report)
        
        # Save report
        report_file = Path(self.output_dir) / "data_sources_report.txt"
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(report_text)
        
        return report_text

# Main execution
async def main():
    """Main function to scrape Vietnamese government data sources"""
    scraper = VietnameseGovernmentDataSources()
    
    try:
        await scraper.initialize()
        
        # Generate data sources report
        report = scraper.generate_data_sources_report()
        print(report)
        
        # Scrape all sources
        logger.info("Starting to scrape Vietnamese government data sources...")
        scraped_data = await scraper.scrape_all_sources()
        
        # Format documents for RAG
        formatted_docs = scraper.format_documents_for_rag(scraped_data)
        
        # Save formatted documents
        await scraper.save_formatted_documents(formatted_docs)
        
        logger.info(f"Scraping completed. Processed {len(formatted_docs)} documents.")
        
    except Exception as e:
        logger.error(f"Error in main execution: {e}")
    finally:
        await scraper.close()

if __name__ == "__main__":
    asyncio.run(main())
