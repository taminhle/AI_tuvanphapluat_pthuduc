"""
Vietnamese Font Encoding and Typography Handler
Ensures proper Vietnamese character display with Times New Roman font as per Ngh? d?nh 30
"""

import re
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

class VietnameseFontHandler:
    """Handles Vietnamese font encoding and typography according to Ngh? d?nh 30"""
    
    def __init__(self):
        # Ngh? d?nh 30 specifies Times New Roman as the standard font for official documents
        self.standard_font = "Times New Roman"
        
        # Common Vietnamese encoding issues and their fixes
        self.encoding_fixes = {
            # Common misencodings
            'ß': 'à', 'á': 'á', 'â': 'â', 'ã': 'ã', 'ä': 'ä',
            'å': 'å', 'æ': 'æ', 'ç': 'ç', 'è': 'è', 'é': 'é',
            'ê': 'ê', 'ë': 'ë', 'ì': 'ì', 'í': 'í', 'î': 'î',
            'ï': 'ï', 'ñ': 'ñ', 'ò': 'ò', 'ó': 'ó', 'ô': 'ô',
            'õ': 'õ', 'ö': 'ö', '÷': '÷', 'ø': 'ø', 'ù': 'ù',
            'ú': 'ú', 'û': 'û', 'ü': 'ü', 'ý': 'ý', 'þ': 'þ',
            'ÿ': 'ÿ',
            
            # Extended Vietnamese characters
            'À': 'À', 'Á': 'Á', 'Â': 'Â', 'Ã': 'Ã', 'Ä': 'Ä',
            'Å': 'Å', 'Æ': 'Æ', 'Ç': 'Ç', 'È': 'È', 'É': 'É',
            'Ê': 'Ê', 'Ë': 'Ë', 'Ì': 'Ì', 'Í': 'Í', 'Î': 'Î',
            'Ï': 'Ï', 'Ð': 'Ð', 'Ñ': 'Ñ', 'Ò': 'Ò', 'Ó': 'Ó',
            'Ô': 'Ô', 'Õ': 'Õ', 'Ö': 'Ö', '×': '×', 'Ø': 'Ø',
            'Ù': 'Ù', 'Ú': 'Ú', 'Û': 'Û', 'Ü': 'Ü', 'Ý': 'Ý',
            'Þ': 'Þ', 'ß': 'ß',
            
            # Vietnamese specific characters
            'â': 'â', 'ô': 'ô', 'ê': 'ê', 'â': 'â', 'ô': 'ô',
            'ê': 'ê', 'ä': 'ä', 'ö': 'ö', 'ü': 'ü',
            
            # Common OCR errors
            'a': 'à', 'a': 'á', 'a': 'â', 'a': 'ã', 'a': 'ä',
            'e': 'è', 'e': 'é', 'e': 'ê', 'e': 'ë',
            'i': 'ì', 'i': 'í', 'i': 'î', 'i': 'ï',
            'o': 'ò', 'o': 'ó', 'o': 'ô', 'o': 'õ', 'o': 'ö',
            'u': 'ù', 'u': 'ú', 'u': 'û', 'u': 'ü',
            'y': 'ý', 'y': 'ÿ',
            'A': 'À', 'A': 'Á', 'A': 'Â', 'A': 'Ã', 'A': 'Ä',
            'E': 'È', 'E': 'É', 'E': 'Ê', 'E': 'Ë',
            'I': 'Ì', 'I': 'Í', 'I': 'Î', 'I': 'Ï',
            'O': 'Ò', 'O': 'Ó', 'O': 'Ô', 'O': 'Õ', 'O': 'Ö',
            'U': 'Ù', 'U': 'Ú', 'U': 'Û', 'U': 'Ü',
            'Y': 'Ý', 'Y': 'ÿ'
        }
        
        # Vietnamese character patterns for validation
        self.vietnamese_patterns = {
            'lowercase': '[àáâãèéêìíòóôõùúýäëïöüç]',
            'uppercase': '[ÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚÝÄËÏÖÜÇ]',
            'combined': '[àáâãèéêìíòóôõùúýäëïöüçÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚÝÄËÏÖÜÇ]',
            'legal_terms': [
                'luâ?t', 'nghê? dê?nh', 'thông tu?', 'quyêt dê?nh',
                'pháp lênh', 'nghê? quyêt', 'chi thi', 'công vân',
                'diêu', 'khoân', 'diêm', 'mû?c', 'chuong',
                'hiêu?u lû?c', 'hiêu?u quâ?n', 'hiêu?u pháp',
                'trách nhiêm', 'quyên', 'nghia vu?', 'biên phap'
            ]
        }
    
    def fix_vietnamese_encoding(self, text: str) -> str:
        """Fix common Vietnamese encoding issues"""
        if not text:
            return text
        
        fixed_text = text
        
        # Apply encoding fixes
        for wrong_char, correct_char in self.encoding_fixes.items():
            fixed_text = fixed_text.replace(wrong_char, correct_char)
        
        # Fix common patterns
        fixed_text = self._fix_common_patterns(fixed_text)
        
        return fixed_text
    
    def _fix_common_patterns(self, text: str) -> str:
        """Fix common Vietnamese text patterns"""
        # Fix spacing around Vietnamese punctuation
        text = re.sub(r'\s+([,.!?;:])', r'\1', text)
        text = re.sub(r'([,.!?;:])\s*', r'\1 ', text)
        
        # Fix Vietnamese specific spacing
        text = re.sub(r'\s+(à|á|â|ã|è|é|ê|ì|í|ò|ó|ô|õ|ù|ú|ý)', r' \1', text)
        text = re.sub(r'(À|Á|Â|Ã|È|É|Ê|Ì|Í|Ò|Ó|Ô|Õ|Ù|Ú|Ý)\s+', r'\1 ', text)
        
        # Fix Vietnamese word combinations
        vietnamese_words = [
            ('quô?c', 'quô?c'), ('hôi', 'hôi'), ('dân', 'dân'),
            ('chính', 'chính'), ('phû?', 'phû?'), ('luâ?t', 'luâ?t'),
            ('nghê?', 'nghê?'), ('dê?nh', 'dê?nh'), ('thông', 'thông'),
            ('tu?', 'tu?'), ('quyêt', 'quyêt'), ('dê?nh', 'dê?nh'),
            ('pháp', 'pháp'), ('lênh', 'lênh'), ('diêu', 'diêu'),
            ('khoân', 'khoân'), ('mû?c', 'mû?c'), ('chuong', 'chuong')
        ]
        
        for wrong, correct in vietnamese_words:
            text = text.replace(wrong, correct)
        
        return text.strip()
    
    def validate_vietnamese_text(self, text: str) -> Dict[str, Any]:
        """Validate Vietnamese text quality"""
        if not text:
            return {
                "is_valid": False,
                "errors": ["Empty text"],
                "vietnamese_ratio": 0,
                "encoding_issues": []
            }
        
        # Count Vietnamese characters
        vietnamese_chars = len(re.findall(self.vietnamese_patterns['combined'], text))
        total_chars = len(text)
        vietnamese_ratio = vietnamese_chars / total_chars if total_chars > 0 else 0
        
        # Check for encoding issues
        encoding_issues = []
        for wrong_char in self.encoding_fixes.keys():
            if wrong_char in text:
                encoding_issues.append(f"Found '{wrong_char}' which should be '{self.encoding_fixes[wrong_char]}'")
        
        # Check for legal terms
        legal_terms_found = []
        for term in self.vietnamese_patterns['legal_terms']:
            if term in text.lower():
                legal_terms_found.append(term)
        
        # Determine validity
        is_valid = vietnamese_ratio > 0.05 and len(encoding_issues) == 0
        
        return {
            "is_valid": is_valid,
            "vietnamese_ratio": vietnamese_ratio,
            "vietnamese_chars_count": vietnamese_chars,
            "total_chars": total_chars,
            "encoding_issues": encoding_issues,
            "legal_terms_found": legal_terms_found,
            "recommended_font": self.standard_font
        }
    
    def generate_css_font_rules(self) -> str:
        """Generate CSS font rules for Vietnamese text according to Ngh? d?nh 30"""
        return f"""
        /* Vietnamese Font Rules - Ngh? d?nh 30 Compliance */
        .vietnamese-text {{
            font-family: "{self.standard_font}", "Times New Roman", Times, serif;
            font-size: 16px;
            line-height: 1.5;
            color: #000000;
            unicode-bidi: embed;
            text-rendering: optimizeLegibility;
        }}
        
        .vietnamese-legal-text {{
            font-family: "{self.standard_font}", "Times New Roman", Times, serif;
            font-size: 14px;
            line-height: 1.6;
            color: #000000;
            text-align: justify;
            unicode-bidi: embed;
            text-rendering: optimizeLegibility;
        }}
        
        .vietnamese-title {{
            font-family: "{self.standard_font}", "Times New Roman", Times, serif;
            font-size: 18px;
            font-weight: bold;
            line-height: 1.4;
            color: #000000;
            unicode-bidi: embed;
            text-rendering: optimizeLegibility;
        }}
        
        .vietnamese-heading {{
            font-family: "{self.standard_font}", "Times New Roman", Times, serif;
            font-size: 16px;
            font-weight: bold;
            line-height: 1.4;
            color: #000000;
            unicode-bidi: embed;
            text-rendering: optimizeLegibility;
        }}
        
        /* Ensure proper Vietnamese character rendering */
        body, html {{
            font-family: "{self.standard_font}", "Times New Roman", Times, serif;
            unicode-bidi: embed;
            text-rendering: optimizeLegibility;
        }}
        
        /* Vietnamese specific optimizations */
        .vietnamese-content {{
            font-family: "{self.standard_font}", "Times New Roman", Times, serif;
            font-size: 16px;
            line-height: 1.5;
            color: #000000;
            unicode-bidi: embed;
            text-rendering: optimizeLegibility;
            -webkit-font-smoothing: antialiased;
            -moz-osx-font-smoothing: grayscale;
        }}
        
        /* Print styles for Vietnamese documents */
        @media print {{
            .vietnamese-text, .vietnamese-legal-text, .vietnamese-title, 
            .vietnamese-heading, .vietnamese-content {{
                font-family: "{self.standard_font}", "Times New Roman", Times, serif !important;
                color: #000000 !important;
            }}
        }}
        """
    
    def generate_html_with_vietnamese_font(self, content: str, title: str = "") -> str:
        """Generate HTML with proper Vietnamese font according to Ngh? d?nh 30"""
        css_rules = self.generate_css_font_rules()
        
        # Fix content encoding
        fixed_content = self.fix_vietnamese_encoding(content)
        fixed_title = self.fix_vietnamese_encoding(title)
        
        html_template = f"""<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{fixed_title}</title>
    <style>
        {css_rules}
        
        body {{
            margin: 0;
            padding: 20px;
            background-color: #ffffff;
        }}
        
        .document-container {{
            max-width: 800px;
            margin: 0 auto;
            background-color: #ffffff;
            padding: 40px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }}
        
        .document-header {{
            text-align: center;
            margin-bottom: 30px;
            border-bottom: 2px solid #000000;
            padding-bottom: 20px;
        }}
        
        .document-title {{
            font-family: "{self.standard_font}", "Times New Roman", Times, serif;
            font-size: 20px;
            font-weight: bold;
            text-align: center;
            margin-bottom: 10px;
            text-transform: uppercase;
        }}
        
        .document-number {{
            font-family: "{self.standard_font}", "Times New Roman", Times, serif;
            font-size: 16px;
            text-align: center;
            margin-bottom: 20px;
        }}
        
        .document-content {{
            font-family: "{self.standard_font}", "Times New Roman", Times, serif;
            font-size: 14px;
            line-height: 1.6;
            text-align: justify;
            margin-bottom: 30px;
        }}
        
        .document-footer {{
            text-align: right;
            margin-top: 50px;
        }}
        
        .signature {{
            font-family: "{self.standard_font}", "Times New Roman", Times, serif;
            font-style: italic;
            margin-top: 50px;
        }}
    </style>
</head>
<body>
    <div class="document-container">
        <div class="document-header">
            <div class="document-title">{fixed_title}</div>
            <div class="document-number">CÔNG HÒA XÃ HÔI CHÚ NGHIA VIÊT NAM</div>
            <div class="document-number">Ðôc lâp - Tû do - Hành phúc</div>
        </div>
        
        <div class="document-content">
            {fixed_content}
        </div>
        
        <div class="document-footer">
            <div class="signature">
                <em>UBND Phû?ng Thû Ðûc, Quân 9, TP.HCM</em>
            </div>
        </div>
    </div>
</body>
</html>"""
        
        return html_template
    
    def process_legal_document(self, content: str, metadata: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Process legal document with proper Vietnamese font handling"""
        # Fix encoding
        fixed_content = self.fix_vietnamese_encoding(content)
        
        # Validate Vietnamese text
        validation_result = self.validate_vietnamese_text(fixed_content)
        
        # Generate HTML output
        title = metadata.get('title', '') if metadata else ''
        html_output = self.generate_html_with_vietnamese_font(fixed_content, title)
        
        return {
            "original_content": content,
            "fixed_content": fixed_content,
            "html_output": html_output,
            "validation": validation_result,
            "font_used": self.standard_font,
            "compliance": "Ngh? d?nh 30",
            "metadata": metadata or {}
        }

# Usage example
def main():
    """Example usage of VietnameseFontHandler"""
    handler = VietnameseFontHandler()
    
    # Example text with encoding issues
    sample_text = "Lu?t v? nhâ? ô? - Ngày ban hành: 25/06/2014"
    
    # Process the text
    result = handler.process_legal_document(sample_text, {
        "title": "LUÂ?T VÊ? NHÀ Ô?",
        "document_number": "45/2014/QH13",
        "issue_date": "25/06/2014"
    })
    
    print("Original:", result["original_content"])
    print("Fixed:", result["fixed_content"])
    print("Validation:", result["validation"])
    
    # Save HTML output
    with open("legal_document_output.html", "w", encoding="utf-8") as f:
        f.write(result["html_output"])
    
    print("HTML output saved to legal_document_output.html")

if __name__ == "__main__":
    main()
