"""
Thu Vien Phap Luat Integration Module
Specialized scraper and processor for thuvienphapluat.vn
"""

import asyncio
import aiohttp
from bs4 import BeautifulSoup
import re
from typing import Dict, List, Any, Optional
from datetime import datetime
import json
import logging
from urllib.parse import urljoin, urlparse

logger = logging.getLogger(__name__)

class ThuVienPhapLuatScraper:
    """Specialized scraper for thuvienphapluat.vn"""
    
    def __init__(self):
        self.base_url = "https://thuvienphapluat.vn"
        self.session = None
        
        # TVPL specific selectors
        self.selectors = {
            "document_links": [
                ".list-item a",
                ".item a", 
                "a[href*='/vanban/']",
                "a[href*='/page/']",
                "table tr a",
                ".content a"
            ],
            "document_title": [
                ".title",
                ".document-title",
                "h1",
                ".page-title"
            ],
            "document_content": [
                ".content",
                ".document-content", 
                "#content",
                ".main-content"
            ],
            "document_meta": [
                ".meta",
                ".document-meta",
                ".info",
                ".metadata"
            ]
        }
        
        # TVPL content patterns
        self.patterns = {
            "document_number": [
                r'(?:sô?\s*)?(\d+/\d{4})',
                r'(?:nghê?\s*dê?nh\s*)?(\d+/\d{4})',
                r'(?:luâ?t\s*)?(\d+/\d{4})',
                r'(?:thông\s*tu?\s*)?(\d+/\d{4})',
                r'(\d+/\d{4}/[A-Z]+)'
            ],
            "date": [
                r'ngày\s+(\d{1,2})\s*tháng\s+(\d{1,2})\s*nãm\s+(\d{4})',
                r'(\d{1,2})[/\-](\d{1,2})[/\-](\d{4})',
                r'(\d{4})[-](\d{1,2})[-](\d{1,2})'
            ],
            "authority": [
                r'(quân hôi|chính phû?|bô?|ûy ban|ubnd)',
                r'(chû? ti?ch|thû? tu?ng|bô? truong)',
                r'(chánh án|viên kiêm sat)'
            ]
        }
    
    async def initialize(self):
        """Initialize HTTP session"""
        self.session = aiohttp.ClientSession(
            timeout=aiohttp.ClientTimeout(total=30),
            headers={
                'User-Agent': 'AI-Legal-Consultation-Bot/1.0'
            }
        )
    
    async def close(self):
        """Close HTTP session"""
        if self.session:
            await self.session.close()
    
    async def scrape_category(self, category_url: str, category_name: str) -> Dict[str, Any]:
        """Scrape a specific category from thuvienphapluat.vn"""
        try:
            logger.info(f"Scraping TVPL category: {category_name}")
            
            html = await self.fetch_page(category_url)
            if not html:
                return {"error": "Failed to fetch page", "documents": []}
            
            soup = BeautifulSoup(html, 'html.parser')
            
            # Extract document links
            documents = []
            links = self.extract_document_links(soup)
            
            for link in links[:50]:  # Limit to 50 documents per category
                try:
                    doc_data = await self.scrape_document(link['url'], link['title'])
                    if doc_data:
                        doc_data['category'] = category_name
                        doc_data['source_type'] = 'thuvienphapluat'
                        documents.append(doc_data)
                    
                    # Add delay to be respectful
                    await asyncio.sleep(0.5)
                    
                except Exception as e:
                    logger.error(f"Error scraping document {link['url']}: {e}")
                    continue
            
            return {
                "category": category_name,
                "url": category_url,
                "documents": documents,
                "total_found": len(documents)
            }
            
        except Exception as e:
            logger.error(f"Error scraping category {category_name}: {e}")
            return {"error": str(e), "documents": []}
    
    def extract_document_links(self, soup: BeautifulSoup) -> List[Dict[str, str]]:
        """Extract document links from page"""
        links = []
        
        for selector in self.selectors["document_links"]:
            elements = soup.select(selector)
            
            for element in elements:
                if element.name == 'a' and element.get('href'):
                    title = element.get_text(strip=True)
                    url = element.get('href')
                    
                    # Filter for legal documents
                    if self.is_legal_document_title(title):
                        # Make URL absolute
                        if url.startswith('/'):
                            url = urljoin(self.base_url, url)
                        
                        links.append({
                            "title": title,
                            "url": url
                        })
            
            if links:
                break
        
        return links
    
    def is_legal_document_title(self, title: str) -> bool:
        """Check if title represents a legal document"""
        legal_keywords = [
            'luâ?t', 'nghê? dê?nh', 'thông tu?', 'quyêt dê?nh',
            'luat', 'nghi dinh', 'thong tu', 'quyet dinh',
            'pháp lênh', 'nghê? quyêt', 'chi thi', 'công vân',
            'phap lenh', 'nghi quyet', 'chi thi', 'cong van',
            'dû? thao', 'tiêu chuân'
        ]
        
        title_lower = title.lower()
        return any(keyword in title_lower for keyword in legal_keywords)
    
    async def scrape_document(self, url: str, title: str) -> Optional[Dict[str, Any]]:
        """Scrape individual document details"""
        try:
            html = await self.fetch_page(url)
            if not html:
                return None
            
            soup = BeautifulSoup(html, 'html.parser')
            
            # Extract document content
            content = self.extract_document_content(soup)
            
            # Extract metadata
            metadata = self.extract_document_metadata(soup, title)
            
            return {
                "title": title,
                "url": url,
                "content": content,
                "metadata": metadata,
                "scraped_at": datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Error scraping document {url}: {e}")
            return None
    
    def extract_document_content(self, soup: BeautifulSoup) -> str:
        """Extract main document content"""
        content = ""
        
        for selector in self.selectors["document_content"]:
            element = soup.select_one(selector)
            if element:
                # Remove navigation and unwanted elements
                for unwanted in element(['nav', 'footer', 'header', 'aside', 'script']):
                    unwanted.decompose()
                
                content = element.get_text(strip=True, separator='\n')
                break
        
        # Fallback to body content
        if not content:
            content = soup.get_text(strip=True, separator='\n')
        
        return content
    
    def extract_document_metadata(self, soup: BeautifulSoup, title: str) -> Dict[str, Any]:
        """Extract document metadata"""
        metadata = {
            "document_number": "",
            "issue_date": "",
            "effective_date": "",
            "authority": "",
            "document_type": "",
            "status": ""
        }
        
        # Try to find metadata section
        meta_element = None
        for selector in self.selectors["document_meta"]:
            meta_element = soup.select_one(selector)
            if meta_element:
                break
        
        if meta_element:
            meta_text = meta_element.get_text()
            
            # Extract document number
            for pattern in self.patterns["document_number"]:
                match = re.search(pattern, meta_text)
                if match:
                    metadata["document_number"] = match.group(1)
                    break
            
            # Extract dates
            for pattern in self.patterns["date"]:
                matches = re.findall(pattern, meta_text)
                if matches:
                    if not metadata["issue_date"]:
                        metadata["issue_date"] = self.format_date(matches[0])
                    elif not metadata["effective_date"]:
                        metadata["effective_date"] = self.format_date(matches[0])
                        break
            
            # Extract authority
            for pattern in self.patterns["authority"]:
                match = re.search(pattern, meta_text, re.IGNORECASE)
                if match:
                    metadata["authority"] = match.group(1)
                    break
        
        # Extract from title if not found in metadata
        if not metadata["document_number"]:
            for pattern in self.patterns["document_number"]:
                match = re.search(pattern, title)
                if match:
                    metadata["document_number"] = match.group(1)
                    break
        
        # Determine document type
        title_lower = title.lower()
        if "luâ?t" in title_lower or "luat" in title_lower:
            metadata["document_type"] = "luat"
        elif "nghê? dê?nh" in title_lower or "nghi dinh" in title_lower:
            metadata["document_type"] = "nghi_dinh"
        elif "thông tu?" in title_lower or "thong tu" in title_lower:
            metadata["document_type"] = "thong_tu"
        elif "quyêt dê?nh" in title_lower or "quyet dinh" in title_lower:
            metadata["document_type"] = "quyet_dinh"
        elif "dû? thao" in title_lower:
            metadata["document_type"] = "du_thao"
        elif "tiêu chuân" in title_lower:
            metadata["document_type"] = "tieu_chuan"
        
        return metadata
    
    def format_date(self, date_tuple) -> str:
        """Format date tuple to DD/MM/YYYY"""
        if len(date_tuple) == 3:
            if len(str(date_tuple[0])) == 4:  # YYYY-MM-DD
                year, month, day = date_tuple
            else:  # DD-MM-YYYY
                day, month, year = date_tuple
            return f"{day.zfill(2)}/{month.zfill(2)}/{year}"
        return ""
    
    async def fetch_page(self, url: str) -> Optional[str]:
        """Fetch webpage content"""
        try:
            async with self.session.get(url) as response:
                if response.status == 200:
                    return await response.text()
                else:
                    logger.warning(f"HTTP {response.status} for {url}")
                    return None
        except Exception as e:
            logger.error(f"Error fetching {url}: {e}")
            return None
    
    async def scrape_all_categories(self) -> Dict[str, Any]:
        """Scrape all major categories from thuvienphapluat.vn"""
        categories = {
            "van_ban_moi": "https://thuvienphapluat.vn/van-ban-moi",
            "phap_luat_moi": "https://thuvienphapluat.vn/tra-cuu-phap-luat-moi.aspx",
            "tra_cuu_van_ban": "https://thuvienphapluat.vn/page/tim-van-ban.aspx",
            "du_thao": "https://thuvienphapluat.vn/page/tim-van-ban.aspx?status=100",
            "tieu_chuan": "https://thuvienphapluat.vn/page/tim-van-ban.aspx?type=39",
            "cong_van": "https://thuvienphapluat.vn/page/tim-van-ban.aspx?type=3",
            "ban_an": "https://thuvienphapluat.vn/page/banan.aspx",
            "hoi_dap": "https://thuvienphapluat.vn/hoi-dap-phap-luat"
        }
        
        results = {
            "source": "thuvienphapluat.vn",
            "scraped_at": datetime.now().isoformat(),
            "categories": {},
            "total_documents": 0
        }
        
        for category_name, category_url in categories.items():
            try:
                category_result = await self.scrape_category(category_url, category_name)
                results["categories"][category_name] = category_result
                results["total_documents"] += len(category_result.get("documents", []))
                
                logger.info(f"Scraped {len(category_result.get('documents', []))} documents from {category_name}")
                
            except Exception as e:
                logger.error(f"Error scraping category {category_name}: {e}")
                results["categories"][category_name] = {"error": str(e), "documents": []}
        
        return results

# Integration with main system
async def scrape_thu_vien_phap_luat() -> Dict[str, Any]:
    """Main function to scrape thuvienphapluat.vn"""
    scraper = ThuVienPhapLuatScraper()
    
    try:
        await scraper.initialize()
        
        # Scrape all categories
        results = await scraper.scrape_all_categories()
        
        # Save results
        output_file = "storage/government_data/thuvienphapluat_data.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        
        logger.info(f"TVPL scraping completed. Total documents: {results['total_documents']}")
        return results
        
    except Exception as e:
        logger.error(f"Error in TVPL scraping: {e}")
        return {"error": str(e)}
    finally:
        await scraper.close()

if __name__ == "__main__":
    asyncio.run(scrape_thu_vien_phap_luat())
