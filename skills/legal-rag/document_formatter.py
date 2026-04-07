"""
Vietnamese Legal Document Format Standards
For AI Legal Consultation System - Quân Thû Ðûc
"""

import json
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime
import re

class VietnameseLegalDocumentFormatter:
    """Standardizes Vietnamese legal documents for consistent processing"""
    
    def __init__(self):
        self.format_standards = {
            "document_types": {
                "luat": {
                    "pattern": r"luâ?t\s+(?:sô?\s*)?(\d+/\d{4})",
                    "title_format": "LUÂ?T SÔ? {number}",
                    "authority": "Quân Hôi",
                    "required_elements": ["diêu", "khoân", "hiêu?u lû?c"]
                },
                "nghi_dinh": {
                    "pattern": r"nghê?\s*dê?nh\s+(?:sô?\s*)?(\d+/\d{4})",
                    "title_format": "NGHÊ? DÊ?NH SÔ? {number}",
                    "authority": "Chính Phû?",
                    "required_elements": ["diêu", "khoân", "hiêu?u quâ?n"]
                },
                "thong_tu": {
                    "pattern": r"thông\s*tu?\s+(?:sô?\s*)?(\d+/\d{4})",
                    "title_format": "THÔNG TU? SÔ? {number}",
                    "authority": "Bô? Tû? Pháp",
                    "required_elements": ["diêu", "khoân"]
                },
                "quyet_dinh": {
                    "pattern": r"quyêt\s*dê?nh\s+(?:sô?\s*)?(\d+/\d{4})",
                    "title_format": "QUYÊ?T DÊ?NH SÔ? {number}",
                    "authority": "UBND",
                    "required_elements": ["mû?c", "diêm"]
                }
            },
            
            "date_formats": {
                "vietnamese": r"ngày\s+(\d{1,2})\s+tháng\s+(\d{1,2})\s+nãm\s+(\d{4})",
                "numeric": r"(\d{1,2})[/\-](\d{1,2})[/\-](\d{4})",
                "iso": r"(\d{4})[-](\d{1,2})[-](\d{1,2})"
            },
            
            "government_bodies": {
                "quan_hoi": "Quân Hôi",
                "chinh_phu": "Chính Phû?",
                "bo_tu_phap": "Bô? Tû? Pháp",
                "ubnd_tp_hcm": "UBND TP.HCM",
                "ubnd_thu_duc": "UBND Quân Thû Ðûc"
            },
            
            "content_structure": {
                "header": ["tieu_de", "so_hieu", "ngay_ban_hanh", "co_quan_ban_hanh"],
                "body": ["chuong", "muc", "dieu", "khoan", "diem"],
                "footer": ["co_quan_ky_ten", "nguoi_ky", "chuc_vu"]
            }
        }
    
    def format_document_metadata(self, raw_text: str, file_path: str = "") -> Dict[str, Any]:
        """Extract and format document metadata"""
        metadata = {
            "file_name": Path(file_path).name if file_path else "",
            "document_type": None,
            "document_number": None,
            "title": None,
            "issue_date": None,
            "effective_date": None,
            "issuing_authority": None,
            "language": "vietnamese",
            "format_version": "1.0",
            "processed_at": datetime.now().isoformat()
        }
        
        # Extract document type and number
        for doc_type, config in self.format_standards["document_types"].items():
            match = re.search(config["pattern"], raw_text, re.IGNORECASE)
            if match:
                metadata["document_type"] = doc_type
                metadata["document_number"] = match.group(1)
                metadata["issuing_authority"] = config["authority"]
                break
        
        # Extract title
        title_patterns = [
            r"LUÂ?T\s+(?:SÔ?\s*)?[\d/]+\s*[^\n]*",
            r"NGHÊ?\s*DÊ?NH\s+(?:SÔ?\s*)?[\d/]+\s*[^\n]*",
            r"THÔNG\s*TU?\s+(?:SÔ?\s*)?[\d/]+\s*[^\n]*",
            r"QUYÊ?T\s*DÊ?NH\s+(?:SÔ?\s*)?[\d/]+\s*[^\n]*"
        ]
        
        for pattern in title_patterns:
            match = re.search(pattern, raw_text, re.MULTILINE | re.IGNORECASE)
            if match:
                metadata["title"] = match.group(0).strip()
                break
        
        # Extract dates
        issue_date = self._extract_date(raw_text, "issue")
        if issue_date:
            metadata["issue_date"] = issue_date
        
        effective_date = self._extract_date(raw_text, "effective")
        if effective_date:
            metadata["effective_date"] = effective_date
        
        return metadata
    
    def _extract_date(self, text: str, date_type: str) -> Optional[str]:
        """Extract and standardize date from text"""
        date_patterns = self.format_standards["date_formats"]
        
        # Keywords for different date types
        keywords = {
            "issue": ["ngày ban hành", "ngày ban", "ngày"],
            "effective": ["hiêu?u lû?c", "hiêu?u quâ?n", "có hiêu?u quâ?n"]
        }
        
        # Find relevant section
        if date_type in keywords:
            for keyword in keywords[date_type]:
                pattern = rf"{keyword}.*?({date_patterns['vietnamese']})"
                match = re.search(pattern, text, re.IGNORECASE)
                if match:
                    return self._standardize_date(match.group(1))
        
        # Try general date extraction
        for format_name, pattern in date_patterns.items():
            matches = re.findall(pattern, text)
            if matches:
                # Return the first match
                return self._standardize_date(matches[0])
        
        return None
    
    def _standardize_date(self, date_tuple) -> str:
        """Standardize date to DD/MM/YYYY format"""
        if len(date_tuple) == 3:
            if len(str(date_tuple[0])) == 4:  # YYYY-MM-DD format
                year, month, day = date_tuple
            else:  # DD-MM-YYYY format
                day, month, year = date_tuple
            
            return f"{day.zfill(2)}/{month.zfill(2)}/{year}"
        
        return ""
    
    def format_content_structure(self, raw_text: str) -> Dict[str, Any]:
        """Format document content structure"""
        structure = {
            "sections": [],
            "total_chapters": 0,
            "total_articles": 0,
            "total_clauses": 0,
            "word_count": len(raw_text.split()),
            "formatted_content": ""
        }
        
        # Split into sections
        sections = re.split(r'(CHUONG\s+[IVX\d]+)', raw_text, flags=re.IGNORECASE)
        
        current_chapter = None
        chapter_count = 0
        article_count = 0
        clause_count = 0
        
        for i, section in enumerate(sections):
            if i % 2 == 1:  # Chapter header
                chapter_count += 1
                current_chapter = {
                    "type": "chapter",
                    "title": section.strip(),
                    "number": chapter_count,
                    "articles": []
                }
                structure["sections"].append(current_chapter)
            else:  # Chapter content
                if current_chapter:
                    # Extract articles
                    articles = re.split(r'(Diêu\s+\d+)', section, flags=re.IGNORECASE)
                    
                    for j, article_part in enumerate(articles):
                        if j % 2 == 1:  # Article header
                            article_count += 1
                            current_article = {
                                "type": "article",
                                "title": article_part.strip(),
                                "number": article_count,
                                "clauses": []
                            }
                            current_chapter["articles"].append(current_article)
                        else:  # Article content
                            if current_article:
                                # Extract clauses
                                clauses = re.split(r'(Khoân\s+\d+)', article_part, flags=re.IGNORECASE)
                                
                                for k, clause_part in enumerate(clauses):
                                    if k % 2 == 1:  # Clause header
                                        clause_count += 1
                                        current_clause = {
                                            "type": "clause",
                                            "title": clause_part.strip(),
                                            "number": clause_count,
                                            "content": ""
                                        }
                                        current_article["clauses"].append(current_clause)
                                    else:  # Clause content
                                        if current_clause:
                                            current_clause["content"] = clause_part.strip()
        
        structure["total_chapters"] = chapter_count
        structure["total_articles"] = article_count
        structure["total_clauses"] = clause_count
        
        # Generate formatted content
        structure["formatted_content"] = self._generate_formatted_text(structure["sections"])
        
        return structure
    
    def _generate_formatted_text(self, sections: List[Dict]) -> str:
        """Generate properly formatted text"""
        formatted_parts = []
        
        for section in sections:
            if section["type"] == "chapter":
                formatted_parts.append(f"\n{section['title'].upper()}")
                
                for article in section["articles"]:
                    formatted_parts.append(f"\n{article['title']}")
                    
                    for clause in article["clauses"]:
                        if clause["content"]:
                            formatted_parts.append(f"\n{clause['title']} {clause['content']}")
        
        return "\n".join(formatted_parts)
    
    def validate_document_format(self, metadata: Dict, structure: Dict) -> Dict[str, Any]:
        """Validate document format compliance"""
        validation = {
            "is_valid": True,
            "errors": [],
            "warnings": [],
            "compliance_score": 0
        }
        
        # Check required metadata
        required_metadata = ["document_type", "document_number", "title", "issue_date"]
        for field in required_metadata:
            if not metadata.get(field):
                validation["errors"].append(f"Missing required metadata: {field}")
                validation["is_valid"] = False
        
        # Check document structure
        if structure["total_articles"] == 0:
            validation["errors"].append("No articles found in document")
            validation["is_valid"] = False
        
        # Check content length
        if structure["word_count"] < 500:
            validation["warnings"].append("Document seems too short for a legal document")
        
        # Calculate compliance score
        total_checks = len(required_metadata) + 2  # +2 for structure and content
        passed_checks = len([f for f in required_metadata if metadata.get(f)])
        
        if structure["total_articles"] > 0:
            passed_checks += 1
        
        if structure["word_count"] >= 500:
            passed_checks += 1
        
        validation["compliance_score"] = (passed_checks / total_checks) * 100
        
        return validation
    
    def create_standardized_document(self, raw_text: str, file_path: str = "") -> Dict[str, Any]:
        """Create standardized legal document"""
        # Extract metadata
        metadata = self.format_document_metadata(raw_text, file_path)
        
        # Format structure
        structure = self.format_content_structure(raw_text)
        
        # Validate format
        validation = self.validate_document_format(metadata, structure)
        
        # Create standardized document
        standardized_doc = {
            "metadata": metadata,
            "structure": structure,
            "validation": validation,
            "raw_text": raw_text,
            "processed_at": datetime.now().isoformat()
        }
        
        return standardized_doc
    
    def save_formatted_document(self, doc: Dict, output_path: str) -> str:
        """Save formatted document to file"""
        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
        
        return str(output_file)
    
    def batch_format_documents(self, input_dir: str, output_dir: str) -> Dict[str, Any]:
        """Batch format all documents in directory"""
        input_path = Path(input_dir)
        output_path = Path(output_dir)
        
        results = {
            "total_files": 0,
            "processed_files": 0,
            "failed_files": 0,
            "errors": []
        }
        
        for file_path in input_path.glob("*.txt"):
            results["total_files"] += 1
            
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    raw_text = f.read()
                
                # Format document
                formatted_doc = self.create_standardized_document(raw_text, str(file_path))
                
                # Save formatted document
                output_file = output_path / f"{file_path.stem}_formatted.json"
                self.save_formatted_document(formatted_doc, str(output_file))
                
                results["processed_files"] += 1
                
            except Exception as e:
                results["failed_files"] += 1
                results["errors"].append(f"Error processing {file_path}: {str(e)}")
        
        return results

# Example usage
def main():
    """Example usage of Vietnamese Legal Document Formatter"""
    formatter = VietnameseLegalDocumentFormatter()
    
    # Example legal document text
    sample_text = """
    LUÂ?T SÔ? 45/2013/QH13
    NGÀY 16 THÁNG 11 NÃM 2013
    
    LUÂ?T VÊ? NHÀ Ô?
    
    CHUONG I
    NHUNG QUY DINH CHUNG
    
    Diêu 1. Pham vi diêu chinh
    Luâ?t này quy dê?nh vê: quyen sô? hû?u nhà ô; phat triên và quan ly nhà ô; quyen, nghia vu cu?a tô chuc, ca nhan liên quan dên nhà ô.
    
    Diêu 2. Ung dung luâ?t
    1. Tô chúc, ca nhan áp dung quy dê?n cu?a luâ?t này dôi vôi nhà ô, công trinh xây dû?ng, công trinh xây dû?ng khác trên dat nông nghiê?p, dat lâm nghiê?p trong khu dân cu, dat nông nghiê?p, dat lâm nghiê?p dã du?c quy hoach dê? xây dû?ng công trinh xây dû?ng khác.
    2. Nhà ô, công trinh xây dû?ng khác trong khu dân cu, công trinh xây dû?ng khác trên dat nông nghiê?p, dat lâm nghiê?p trong khu dân cu, dat nông nghiê?p, dat lâm nghiê?p dã du?c quy hoach dê? xây dû?ng công trinh xây dû?ng khác du?c áp dung quy dê?n cu?a luâ?t này.
    """
    
    # Format document
    formatted_doc = formatter.create_standardized_document(sample_text)
    
    # Print results
    print("Document Metadata:")
    print(json.dumps(formatted_doc["metadata"], ensure_ascii=False, indent=2))
    
    print("\nDocument Structure:")
    print(f"Chapters: {formatted_doc['structure']['total_chapters']}")
    print(f"Articles: {formatted_doc['structure']['total_articles']}")
    print(f"Clauses: {formatted_doc['structure']['total_clauses']}")
    
    print("\nValidation:")
    print(json.dumps(formatted_doc["validation"], ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
