/**
 * React Components Validation Script
 * Validates React components against government standards and accessibility requirements
 */

const fs = require('fs');
const path = require('path');

class ReactComponentValidator {
  constructor() {
    this.validationRules = {
      // Government branding requirements
      governmentColors: {
        primary: '#C41E3A',      // Government Red
        secondary: '#FFC107',   // Government Yellow
        dark: '#1A237E',        // Official Blue
        light: '#F5F5F5',       // Background
        text: '#424242'         // Text color
      },
      
      // Accessibility requirements
      accessibilityRules: {
        minFontSize: 16,        // Minimum font size for elderly
        minTouchTarget: 48,     // Minimum touch target size
        contrastRatio: 4.5,     // WCAG AA contrast ratio
        maxLineLength: 80       // Maximum line length for readability
      },
      
      // Component structure requirements
      componentRules: {
        mustHaveProps: true,
        mustHaveTypescript: true,
        mustHaveTests: true,
        mustHaveAccessibility: true
      },
      
      // Vietnamese language support
      vietnameseSupport: {
        fontFamily: 'Roboto',
        unicodeSupport: true,
        diacriticsRequired: true
      }
    };
    
    this.errors = [];
    this.warnings = [];
    this.passed = 0;
    this.failed = 0;
  }

  /**
   * Validate React component file
   * @param {string} filePath - Path to React component file
   */
  validateComponent(filePath) {
    console.log(`Validating: ${filePath}`);
    
    try {
      const content = fs.readFileSync(filePath, 'utf8');
      const fileName = path.basename(filePath);
      
      // Reset counters
      this.errors = [];
      this.warnings = [];
      
      // 1. Check file extension
      if (!fileName.endsWith('.tsx') && !fileName.endsWith('.jsx')) {
        this.errors.push('Component must be TypeScript (.tsx) or JavaScript (.jsx)');
      }
      
      // 2. Check TypeScript usage
      if (fileName.endsWith('.tsx')) {
        this.validateTypeScript(content);
      }
      
      // 3. Check component structure
      this.validateComponentStructure(content);
      
      // 4. Check accessibility
      this.validateAccessibility(content);
      
      // 5. Check government branding
      this.validateGovernmentBranding(content);
      
      // 6. Check Vietnamese language support
      this.validateVietnameseSupport(content);
      
      // 7. Check responsive design
      this.validateResponsiveDesign(content);
      
      // 8. Check component best practices
      this.validateBestPractices(content);
      
      // Report results
      this.reportResults(fileName);
      
    } catch (error) {
      console.error(`Error validating ${filePath}:`, error.message);
      this.failed++;
    }
  }

  /**
   * Validate TypeScript usage
   * @param {string} content - File content
   */
  validateTypeScript(content) {
    // Check for interface/type definitions
    if (!content.includes('interface') && !content.includes('type')) {
      this.warnings.push('Consider using TypeScript interfaces for props');
    }
    
    // Check for proper typing
    if (content.includes('any')) {
      this.errors.push('Avoid using "any" type - use proper TypeScript types');
    }
    
    // Check for React.FC usage
    if (!content.includes('React.FC') && !content.includes('React.FunctionComponent')) {
      this.warnings.push('Consider using React.FC for function components');
    }
  }

  /**
   * Validate component structure
   * @param {string} content - File content
   */
  validateComponentStructure(content) {
    // Check for proper export
    if (!content.includes('export default') && !content.includes('export {')) {
      this.errors.push('Component must have proper export');
    }
    
    // Check for React import
    if (!content.includes('import React')) {
      this.errors.push('Component must import React');
    }
    
    // Check for component name (PascalCase)
    const componentMatch = content.match(/export\s+(default\s+)?(?:const|function|class)\s+([A-Z][a-zA-Z0-9]*)/);
    if (!componentMatch) {
      this.errors.push('Component name must follow PascalCase convention');
    }
    
    // Check for props interface
    if (content.includes('React.FC') && !content.includes('Props')) {
      this.warnings.push('Consider defining Props interface for better type safety');
    }
  }

  /**
   * Validate accessibility requirements
   * @param {string} content - File content
   */
  validateAccessibility(content) {
    // Check for ARIA attributes
    if (content.includes('button') && !content.includes('aria-')) {
      this.warnings.push('Consider adding ARIA attributes for better accessibility');
    }
    
    // Check for alt text on images
    if (content.includes('<img') && !content.includes('alt=')) {
      this.errors.push('Images must have alt text for accessibility');
    }
    
    // Check for semantic HTML
    const semanticElements = ['header', 'nav', 'main', 'section', 'article', 'aside', 'footer'];
    const hasSemantic = semanticElements.some(el => content.includes(`<${el}`));
    if (!hasSemantic) {
      this.warnings.push('Consider using semantic HTML elements');
    }
    
    // Check for form labels
    if (content.includes('<input') && !content.includes('<label')) {
      this.warnings.push('Form inputs should have associated labels');
    }
    
    // Check for keyboard navigation
    if (content.includes('onClick') && !content.includes('onKeyDown') && !content.includes('tabIndex')) {
      this.warnings.push('Interactive elements should support keyboard navigation');
    }
  }

  /**
   * Validate government branding compliance
   * @param {string} content - File content
   */
  validateGovernmentBranding(content) {
    const colors = this.validationRules.governmentColors;
    
    // Check for primary color usage
    if (!content.includes(colors.primary) && !content.includes('#C41E3A')) {
      this.warnings.push('Consider using government primary color (#C41E3A)');
    }
    
    // Check for secondary color usage
    if (!content.includes(colors.secondary) && !content.includes('#FFC107')) {
      this.warnings.push('Consider using government secondary color (#FFC107)');
    }
    
    // Check for proper color palette
    const disallowedColors = ['#FF0000', '#00FF00', '#0000FF']; // Pure RGB colors
    const hasDisallowedColors = disallowedColors.some(color => content.includes(color));
    if (hasDisallowedColors) {
      this.warnings.push('Use government-approved color palette instead of pure RGB colors');
    }
    
    // Check for government branding elements
    if (!content.includes('Quân Thû Ðûc') && !content.includes('UBND') && !content.includes('Chính Quyên')) {
      this.warnings.push('Consider including government branding elements');
    }
  }

  /**
   * Validate Vietnamese language support
   * @param {string} content - File content
   */
  validateVietnameseSupport(content) {
    // Check for Vietnamese characters
    const vietnameseRegex = /[àáâãèéêìíòóôõùúýäëïöüçÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚÝÄËÏÖÜÇ]/;
    if (!vietnameseRegex.test(content)) {
      this.warnings.push('Consider including Vietnamese text content');
    }
    
    // Check for proper font family
    if (!content.includes('Roboto') && !content.includes('font-family')) {
      this.warnings.push('Consider using Roboto font family for Vietnamese support');
    }
    
    // Check for UTF-8 encoding
    if (content.includes('charset') && !content.includes('utf-8')) {
      this.errors.push('Use UTF-8 encoding for Vietnamese character support');
    }
  }

  /**
   * Validate responsive design
   * @param {string} content - File content
   */
  validateResponsiveDesign(content) {
    // Check for media queries
    if (!content.includes('@media') && !content.includes('responsive')) {
      this.warnings.push('Consider adding responsive design with media queries');
    }
    
    // Check for mobile-first approach
    if (content.includes('max-width') && !content.includes('min-width')) {
      this.warnings.push('Consider mobile-first approach with min-width media queries');
    }
    
    // Check for flexible layouts
    if (!content.includes('flex') && !content.includes('grid')) {
      this.warnings.push('Consider using flexbox or grid for responsive layouts');
    }
    
    // Check for viewport meta tag (for HTML components)
    if (content.includes('<meta') && !content.includes('viewport')) {
      this.warnings.push('Include viewport meta tag for responsive design');
    }
  }

  /**
   * Validate React best practices
   * @param {string} content - File content
   */
  validateBestPractices(content) {
    // Check for proper key usage in lists
    if (content.includes('.map(') && !content.includes('key=')) {
      this.errors.push('List elements must have proper key props');
    }
    
    // Check for useState usage
    if (content.includes('useState') && !content.includes('import { useState }')) {
      this.errors.push('useState must be imported from React');
    }
    
    // Check for proper event handlers
    if (content.includes('onClick') && content.includes('function(')) {
      this.warnings.push('Avoid inline function definitions in event handlers');
    }
    
    // Check for proper error boundaries
    if (content.includes('try') && !content.includes('ErrorBoundary')) {
      this.warnings.push('Consider using Error Boundaries for better error handling');
    }
    
    // Check for proper loading states
    if (content.includes('async') && !content.includes('loading')) {
      this.warnings.push('Consider adding loading states for async operations');
    }
  }

  /**
   * Report validation results
   * @param {string} fileName - File name
   */
  reportResults(fileName) {
    console.log(`\n${'='.repeat(60)}`);
    console.log(`Validation Report: ${fileName}`);
    console.log(`${'='.repeat(60)}`);
    
    if (this.errors.length === 0 && this.warnings.length === 0) {
      console.log('Status: PASSED');
      this.passed++;
    } else {
      console.log('Status: FAILED');
      this.failed++;
    }
    
    if (this.errors.length > 0) {
      console.log('\nERRORS:');
      this.errors.forEach((error, index) => {
        console.log(`  ${index + 1}. ${error}`);
      });
    }
    
    if (this.warnings.length > 0) {
      console.log('\nWARNINGS:');
      this.warnings.forEach((warning, index) => {
        console.log(`  ${index + 1}. ${warning}`);
      });
    }
    
    console.log(`\nSummary: ${this.errors.length} errors, ${this.warnings.length} warnings`);
    console.log(`${'='.repeat(60)}\n`);
  }

  /**
   * Validate all components in directory
   * @param {string} directory - Directory path
   */
  validateDirectory(directory) {
    console.log(`Validating React components in: ${directory}`);
    
    try {
      const files = fs.readdirSync(directory);
      const componentFiles = files.filter(file => 
        file.endsWith('.tsx') || file.endsWith('.jsx')
      );
      
      if (componentFiles.length === 0) {
        console.log('No React component files found');
        return;
      }
      
      componentFiles.forEach(file => {
        const filePath = path.join(directory, file);
        this.validateComponent(filePath);
      });
      
      // Overall summary
      console.log(`\n${'='.repeat(60)}`);
      console.log('OVERALL SUMMARY');
      console.log(`${'='.repeat(60)}`);
      console.log(`Passed: ${this.passed}`);
      console.log(`Failed: ${this.failed}`);
      console.log(`Total: ${this.passed + this.failed}`);
      console.log(`${'='.repeat(60)}`);
      
    } catch (error) {
      console.error(`Error reading directory ${directory}:`, error.message);
    }
  }
}

// Command line interface
if (require.main === module) {
  const args = process.argv.slice(2);
  
  if (args.length === 0) {
    console.log('Usage: node validate.js <component-file-or-directory>');
    console.log('Example: node validate.js examples/gold-standard-card.tsx');
    console.log('Example: node validate.js examples/');
    process.exit(1);
  }
  
  const validator = new ReactComponentValidator();
  const target = args[0];
  
  if (fs.statSync(target).isDirectory()) {
    validator.validateDirectory(target);
  } else {
    validator.validateComponent(target);
  }
}

module.exports = ReactComponentValidator;
