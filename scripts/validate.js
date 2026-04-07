/**
 * PDF Validation Script for AI Legal Consultation System
 * Validates uploaded legal documents before processing
 * Based on validate-skills.yml configuration
 */

const fs = require('fs');
const path = require('path');
const pdf = require('pdf-parse');
const crypto = require('crypto');

class PDFValidator {
  constructor() {
    this.validationRules = {
      // File size limits (in MB)
      maxFileSize: 50,
      minFileSize: 0.1,
      
      // Required content patterns for legal documents
      legalDocumentPatterns: [
        /bô? luâ?t/i,
        /nghê? dê?nh/i,
        /thông tu?/i,
        /quyêt dê?nh/i,
        /công vân/i,
        /hiê'n pháp/i,
        /pháp luâ?t/i,
        /quân hôi/i,
        /ûy ban nhân dân/i,
        /chính phû?/i,
        /bô? tà?i chính/i,
        /bô? công an/i,
        /bô? y tê?/i,
        /bô? giáo duc/i,
        /bô? giao thông vân ta?i/i,
        /bô? xây dû?ng/i,
        /bô? nông nghiê?p và phát triên nông thôn/i,
        /bô? công thuong/i,
        /bô? khoa hoc và công nghê?/i,
        /bô? vân hóa thê thao và du lich/i,
        /bô? lao dô?ng thuong binh và xã hôi/i,
        /bô? tài nguyên và môi truong/i,
        /bô? thông tin và truyên thông/i,
        /bô? ngoai giao/i,
        /bô? quôc phòng/i,
        /bô? công an/i,
        /bô? nôi vu?/i
      ],
      
      // Vietnamese legal document structure patterns
      structurePatterns: [
        /sô?:?\s*\d+/i,  // Document number
        /ngày\s+\d{1,2}\s+tháng\s+\d{1,2}\s+nãm\s+\d{4}/i,  // Date format
        /côn hô?i\s+nãm/i,  // Assembly year
        /quôc hôi/i,  // National Assembly
        /ûy ban thuong vu? quôc hôi/i,  // Standing Committee
        /chû? ti?ch nû?ô?c/i,  // President
        /chû? ti?ch quôc hôi/i,  // National Assembly Chairman
        /thû? tu?ng/i,  // Prime Minister
        /bô? truong/i,  // Minister
        /chánh án/i,  // Chief Justice
        /viên kiêm sat/i,  // Prosecutor
        /dê? luâ?t/i,  // Ordinance
        /luâ?t/i,  // Law
        /phû lû?c/i,  // Appendix
        /diêu/i,  // Article
        /khoân/i,  // Clause
        /diêm/i,  // Point
        /mû?c/i,  // Section
        /chuong/i,  // Chapter
      ],
      
      // Forbidden content patterns
      forbiddenPatterns: [
        /password/i,
        /confidential/i,
        /top secret/i,
        /mâ?t/i,
        /nhây mât/i,
        /tôi quô?c gia/i,
        /an ninh quô?c gia/i,
        /quân sû?/i,
        /phòng thû?/i,
        /tình báo/i
      ],
      
      // Required Vietnamese characters
      vietnameseChars: /[àáâãèéêìíòóôõùúýäëïöüçÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚÝÄËÏÖÜÇ]/,
      
      // Minimum content length
      minContentLength: 1000,
      
      // Maximum pages allowed
      maxPages: 500
    };
  }

  /**
   * Validate PDF file before processing
   * @param {string} filePath - Path to PDF file
   * @returns {Promise<Object>} - Validation result
   */
  async validatePDF(filePath) {
    const result = {
      isValid: false,
      errors: [],
      warnings: [],
      metadata: {},
      processingTime: 0
    };

    const startTime = Date.now();

    try {
      // Check if file exists
      if (!fs.existsSync(filePath)) {
        result.errors.push('File không tô?n ta?i');
        return result;
      }

      // Get file stats
      const stats = fs.statSync(filePath);
      const fileSizeMB = stats.size / (1024 * 1024);

      // Validate file size
      if (fileSizeMB > this.validationRules.maxFileSize) {
        result.errors.push(`Kích thu?c file vuô't qua giói ha?n (${fileSizeMB.toFixed(2)}MB > ${this.validationRules.maxFileSize}MB)`);
      }

      if (fileSizeMB < this.validationRules.minFileSize) {
        result.errors.push(`Kích thu?c file quá nhô? (${fileSizeMB.toFixed(2)}MB < ${this.validationRules.minFileSize}MB)`);
      }

      // Parse PDF content
      const pdfData = await fs.promises.readFile(filePath);
      const pdfBuffer = Buffer.from(pdfData);
      
      const pdfParseResult = await pdf(pdfBuffer);
      
      // Extract metadata
      result.metadata = {
        fileName: path.basename(filePath),
        fileSize: stats.size,
        fileSizeMB: fileSizeMB,
        pageCount: pdfParseResult.numpages,
        info: pdfParseResult.info,
        metadata: pdfParseResult.metadata
      };

      // Validate page count
      if (pdfParseResult.numpages > this.validationRules.maxPages) {
        result.errors.push(`Sô? trang vuô't qua giói ha?n (${pdfParseResult.numpages} > ${this.validationRules.maxPages})`);
      }

      // Validate content
      const contentValidation = this.validateContent(pdfParseResult.text);
      result.errors.push(...contentValidation.errors);
      result.warnings.push(...contentValidation.warnings);

      // Check for Vietnamese content
      if (!this.validationRules.vietnameseChars.test(pdfParseResult.text)) {
        result.warnings.push('Không phát hiên ký tu? Tiê?ng Viê?t, có thê? không pha?i tài liê?u pháp luâ?t Viê?t Nam');
      }

      // Generate content hash for integrity check
      result.metadata.contentHash = crypto.createHash('sha256').update(pdfParseResult.text).digest('hex');

      // Final validation result
      result.isValid = result.errors.length === 0;
      result.processingTime = Date.now() - startTime;

    } catch (error) {
      result.errors.push(`Lõi khi dô.c file PDF: ${error.message}`);
      result.processingTime = Date.now() - startTime;
    }

    return result;
  }

  /**
   * Validate PDF content against legal document patterns
   * @param {string} text - PDF text content
   * @returns {Object} - Content validation result
   */
  validateContent(text) {
    const result = {
      errors: [],
      warnings: []
    };

    // Check minimum content length
    if (text.length < this.validationRules.minContentLength) {
      result.errors.push(`Nôi dung quá ngân (${text.length} ký tu? < ${this.validationRules.minContentLength} ký tu?)`);
    }

    // Check for legal document patterns
    const hasLegalPatterns = this.validationRules.legalDocumentPatterns.some(pattern => 
      pattern.test(text)
    );

    if (!hasLegalPatterns) {
      result.warnings.push('Không phát hiên mô? trâu pháp luâ?t thông thuông, có thê? không pha?i tài liê?u pháp luâ?t');
    }

    // Check for document structure
    const hasStructurePatterns = this.validationRules.structurePatterns.some(pattern => 
      pattern.test(text)
    );

    if (!hasStructurePatterns) {
      result.warnings.push('Không phát hiên câ'u trúc tài liê?u pháp luâât tiêu chuân');
    }

    // Check for forbidden content
    const hasForbiddenPatterns = this.validationRules.forbiddenPatterns.some(pattern => 
      pattern.test(text)
    );

    if (hasForbiddenPatterns) {
      result.errors.push('Phát hiên nôi dung câm/không cho phép trong tài liê?u');
    }

    // Check for Vietnamese legal document numbering
    const articleCount = (text.match(/diêu\s+\d+/gi) || []).length;
    const clauseCount = (text.match(/khoân\s+\d+/gi) || []).length;

    if (articleCount === 0 && clauseCount === 0) {
      result.warnings.push('Không phát hiên diêu/khoân trong tài liê?u pháp luâât');
    }

    return result;
  }

  /**
   * Generate validation report
   * @param {Object} validationResult - Validation result
   * @returns {string} - Formatted report
   */
  generateReport(validationResult) {
    let report = '';
    
    report += '=' .repeat(80) + '\n';
    report += 'BÁO CÁO KIÊM TRA TÀI LIÊ?U PHÁP LUÂ?T\n';
    report += '=' .repeat(80) + '\n\n';
    
    report += `Tên file: ${validationResult.metadata.fileName}\n`;
    report += `Kích thu?c: ${validationResult.metadata.fileSizeMB.toFixed(2)} MB\n`;
    report += `Sô? trang: ${validationResult.metadata.pageCount}\n`;
    report += `Thôi gian xû ly: ${validationResult.processingTime}ms\n`;
    report += `Hash nôi dung: ${validationResult.metadata.contentHash}\n\n`;
    
    report += `Kê't qua: ${validationResult.isValid ? 'HÔ.P LÊ?' : 'KHÔNG HÔ.P LÊ?'}\n\n`;
    
    if (validationResult.errors.length > 0) {
      report += 'LÔ?I:\n';
      report += '-'.repeat(40) + '\n';
      validationResult.errors.forEach((error, index) => {
        report += `${index + 1}. ${error}\n`;
      });
      report += '\n';
    }
    
    if (validationResult.warnings.length > 0) {
      report += 'CÃNH BÁO:\n';
      report += '-'.repeat(40) + '\n';
      validationResult.warnings.forEach((warning, index) => {
        report += `${index + 1}. ${warning}\n`;
      });
      report += '\n';
    }
    
    if (validationResult.isValid) {
      report += 'Tài liê?u ûa chua?n bê? du?c xû ly bê?i hê thô?ng AI.\n';
    } else {
      report += 'Tài liê?u không thoa? mãn yêu câu?. Vui lòng kiê'm tra lai và ta?i lên lân nû?a.\n';
    }
    
    report += '=' .repeat(80) + '\n';
    
    return report;
  }

  /**
   * Save validation report to file
   * @param {Object} validationResult - Validation result
   * @param {string} outputDir - Output directory
   * @returns {string} - Report file path
   */
  saveReport(validationResult, outputDir = './validation-reports') {
    if (!fs.existsSync(outputDir)) {
      fs.mkdirSync(outputDir, { recursive: true });
    }

    const report = this.generateReport(validationResult);
    const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
    const fileName = `validation-${path.basename(validationResult.metadata.fileName, '.pdf')}-${timestamp}.txt`;
    const reportPath = path.join(outputDir, fileName);

    fs.writeFileSync(reportPath, report, 'utf8');
    
    return reportPath;
  }
}

// Command line interface
if (require.main === module) {
  const args = process.argv.slice(2);
  
  if (args.length === 0) {
    console.log('Sû? du?ng: node validate.js <path-to-pdf-file> [output-directory]');
    console.log('Ví du?: node validate.js ./sample.pdf ./reports');
    process.exit(1);
  }

  const filePath = args[0];
  const outputDir = args[1] || './validation-reports';
  
  const validator = new PDFValidator();
  
  console.log('Dang kiê'm tra tài liê?u...');
  
  validator.validatePDF(filePath)
    .then(result => {
      console.log('\n' + validator.generateReport(result));
      
      const reportPath = validator.saveReport(result, outputDir);
      console.log(`\nBáo cáo ã du?c luu ta?i: ${reportPath}`);
      
      process.exit(result.isValid ? 0 : 1);
    })
    .catch(error => {
      console.error('Lõi nghiêm trong:', error.message);
      process.exit(1);
    });
}

module.exports = PDFValidator;
