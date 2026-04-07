# Component Library - AI Legal Consultation System

## Overview
This document defines the component library standards for the AI Legal Consultation System, ensuring consistency across all React components.

## Design System Principles

### 1. Government Branding Compliance
All components must follow the government color scheme:
- **Primary Red**: `#C41E3A` - For primary actions and headers
- **Secondary Yellow**: `#FFC107` - For highlights and secondary actions  
- **Dark Blue**: `#1A237E` - For text and official elements
- **Light Gray**: `#F5F5F5` - For backgrounds
- **Text Gray**: `#424242` - For body text

### 2. Accessibility Requirements (WCAG 2.1 AA)
- **Minimum font size**: 16px for body text, 18px for large text
- **Touch targets**: Minimum 48x48px for interactive elements
- **Color contrast**: 4.5:1 for normal text, 3:1 for large text
- **Keyboard navigation**: All interactive elements must be keyboard accessible
- **Screen reader support**: Proper ARIA labels and semantic HTML

### 3. Vietnamese Language Support
- **Font family**: Roboto for optimal Vietnamese character rendering
- **Character encoding**: UTF-8 for proper diacritics display
- **Text direction**: Left-to-right with proper spacing for Vietnamese text
- **Line height**: 1.5 for improved readability

## Component Categories

### 1. Layout Components
#### Container
```tsx
interface ContainerProps {
  children: React.ReactNode;
  maxWidth?: 'sm' | 'md' | 'lg' | 'xl' | 'full';
  padding?: 'sm' | 'md' | 'lg';
  backgroundColor?: string;
}
```

#### Grid
```tsx
interface GridProps {
  children: React.ReactNode;
  columns?: number;
  gap?: 'sm' | 'md' | 'lg';
  responsive?: boolean;
}
```

### 2. Navigation Components
#### Header
```tsx
interface HeaderProps {
  title: string;
  subtitle?: string;
  showLogo?: boolean;
  navigationItems?: NavigationItem[];
  userMenu?: boolean;
}
```

#### Breadcrumb
```tsx
interface BreadcrumbProps {
  items: BreadcrumbItem[];
  separator?: string;
  homeIcon?: boolean;
}
```

### 3. Form Components
#### Input Field
```tsx
interface InputFieldProps {
  label: string;
  placeholder?: string;
  value?: string;
  onChange?: (value: string) => void;
  error?: string;
  required?: boolean;
  disabled?: boolean;
  type?: 'text' | 'email' | 'password' | 'number';
}
```

#### File Upload
```tsx
interface FileUploadProps {
  accept?: string;
  maxSize?: number;
  multiple?: boolean;
  onUpload?: (files: File[]) => void;
  label?: string;
  helpText?: string;
}
```

### 4. Data Display Components
#### Card
```tsx
interface CardProps {
  title: string;
  description?: string;
  actions?: React.ReactNode;
  status?: 'active' | 'pending' | 'archived';
  metadata?: Record<string, any>;
  onClick?: () => void;
}
```

#### Table
```tsx
interface TableProps<T> {
  data: T[];
  columns: TableColumn<T>[];
  pagination?: boolean;
  sortable?: boolean;
  filterable?: boolean;
  onRowClick?: (item: T) => void;
}
```

### 5. Feedback Components
#### Alert
```tsx
interface AlertProps {
  type: 'success' | 'warning' | 'error' | 'info';
  title: string;
  message?: string;
  closable?: boolean;
  onClose?: () => void;
}
```

#### Loading Spinner
```tsx
interface LoadingSpinnerProps {
  size?: 'sm' | 'md' | 'lg';
  text?: string;
  overlay?: boolean;
}
```

## Component Standards

### 1. Naming Conventions
- **Component names**: PascalCase (e.g., `LegalDocumentCard`)
- **Props interfaces**: ComponentName + Props (e.g., `LegalDocumentCardProps`)
- **File names**: kebab-case (e.g., `legal-document-card.tsx`)

### 2. File Structure
```
components/
  component-name/
    index.ts                 # Export file
    component-name.tsx       # Main component
    component-name.test.tsx  # Tests
    component-name.stories.tsx # Storybook stories
    styles.ts               # Component styles
    types.ts                # Type definitions
```

### 3. TypeScript Standards
- All components must use TypeScript
- Define interfaces for all props
- Use proper typing for event handlers
- Avoid `any` type usage
- Use generic types where appropriate

### 4. Accessibility Standards
- Use semantic HTML elements
- Provide proper ARIA labels
- Implement keyboard navigation
- Include focus indicators
- Add screen reader announcements

### 5. Performance Standards
- Use React.memo for expensive components
- Implement proper loading states
- Optimize re-renders with useCallback/useMemo
- Lazy load heavy components
- Implement proper error boundaries

## Usage Guidelines

### 1. Import Patterns
```tsx
// Preferred: Named imports
import { LegalDocumentCard, Button, Input } from '@/components';

// Avoid: Default imports for multiple components
import * as Components from '@/components';
```

### 2. Component Composition
```tsx
// Good: Compose components for complex UI
const DocumentManagement = () => {
  return (
    <Container maxWidth="lg">
      <Header title="Quan Ly Tai Lieu" />
      <Card>
        <FileUpload onUpload={handleUpload} />
        <DocumentList documents={documents} />
      </Card>
    </Container>
  );
};
```

### 3. State Management
- Use local state for component-specific data
- Lift state up for shared data
- Consider Context API for global state
- Use proper loading and error states

## Testing Standards

### 1. Unit Tests
- Test all component variations
- Test user interactions
- Test accessibility features
- Mock external dependencies

### 2. Integration Tests
- Test component composition
- Test data flow
- Test user workflows
- Test error scenarios

### 3. Visual Testing
- Use Storybook for component documentation
- Test responsive design
- Test visual consistency
- Test accessibility visually

## Migration Guide

### From Existing Components
1. Update color scheme to government branding
2. Add proper TypeScript interfaces
3. Implement accessibility features
4. Add Vietnamese language support
5. Update component structure

### Best Practices
1. Always use design tokens from `design-tokens.json`
2. Follow the established naming conventions
3. Include proper error handling
4. Add loading states for async operations
5. Test with screen readers

## Component Library Tools

### 1. Development Tools
- **Storybook**: Component documentation and testing
- **ESLint**: Code quality and consistency
- **Prettier**: Code formatting
- **TypeScript**: Type safety

### 2. Build Tools
- **Vite**: Fast development and building
- **Rollup**: Library bundling
- **PostCSS**: CSS processing
- **Sass**: CSS preprocessing

### 3. Testing Tools
- **Jest**: Unit testing framework
- **React Testing Library**: Component testing
- **Cypress**: End-to-end testing
- **Axe**: Accessibility testing

## Maintenance

### 1. Version Control
- Use semantic versioning
- Maintain CHANGELOG.md
- Tag releases properly
- Document breaking changes

### 2. Documentation
- Keep README files updated
- Document all props and events
- Provide usage examples
- Include accessibility notes

### 3. Performance Monitoring
- Monitor bundle size
- Track component performance
- Identify optimization opportunities
- Regular dependency updates
