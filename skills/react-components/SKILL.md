# React Components Skill - Agent Skills Standard

## Overview
Converts Stitch screens to React component systems with automated validation and design token consistency for the AI Legal Consultation System.

## Mission Control
This skill transforms UI designs into production-ready React components following government branding standards and accessibility requirements.

## Installation
```bash
npx skills add google-labs-code/stitch-skills --skill react:components --global
```

## Usage
1. Place Stitch screen files in `examples/` directory
2. Run validation script: `node scripts/validate.js`
3. Generated React components will appear in `output/`

## Validation Rules
- Government color scheme compliance (Red: #C41E3A, Yellow: #FFC107)
- Accessibility standards (WCAG 2.1 AA)
- Vietnamese language support
- Mobile-responsive design
- Component reusability

## Resources
- Design tokens: `resources/design-tokens.json`
- Component library: `resources/component-library.md`
- Accessibility checklist: `resources/accessibility-checklist.md`
