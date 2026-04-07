# Accessibility Checklist - AI Legal Consultation System

## WCAG 2.1 AA Compliance Checklist

### 1. Perceivable (Information must be presentable in ways users can perceive)

#### 1.1 Text Alternatives
- [ ] **Images**: All meaningful images have descriptive alt text
  - [ ] Decorative images have `alt=""` or `role="presentation"`
  - [ ] Complex images have long descriptions
  - [ ] MC avatar images have proper alt text

- [ ] **Icons**: All icons have text alternatives
  - [ ] Font icons have aria-labels
  - [ ] SVG icons have `<title>` elements
  - [ ] Button icons are accessible

- [ ] **Charts & Graphs**: Data visualizations have text descriptions
  - [ ] Chart data available in table format
  - [ ] Graph trends described in text
  - [ ] Color-coded data has patterns/text

#### 1.2 Time-based Media
- [ ] **Videos**: All MC videos have captions
  - [ ] Vietnamese captions for legal content
  - [ ] Synchronized captions available
  - [ ] Sign language interpretation option

- [ ] **Audio**: Audio content has transcripts
  - [ ] TTS outputs have text display
  - [ ] Audio-only content has visual indicators

#### 1.3 Adaptable
- [ ] **Structure**: Content can be presented in different ways
  - [ ] Semantic HTML5 elements used properly
  - [ ] Heading structure is logical (h1-h6)
  - [ ] Lists are marked up correctly
  - [ ] Tables have proper headers

- [ ] **Order**: Content reading order is preserved
  - [ ] CSS doesn't change reading order
  - [ ] Focus order matches visual order
  - [ ] Mobile layout maintains order

#### 1.4 Distinguishable
- [ ] **Color**: Color is not the only means of conveying information
  - [ ] Links have underlines or other indicators
  - [ ] Error states use icons/text in addition to color
  - [ ] Status indicators have text labels
  - [ ] Government colors meet contrast requirements

- [ ] **Audio**: Audio is not the only means of conveying information
  - [ ] Visual indicators for audio alerts
  - [ ] Text alternatives for audio content

- [ ] **Contrast**: Text and UI elements have sufficient contrast
  - [ ] Normal text: 4.5:1 contrast ratio minimum
  - [ ] Large text (18px+): 3:1 contrast ratio minimum
  - [ ] UI components: 3:1 contrast ratio minimum
  - [ ] Government red (#C41E3A) on white meets contrast
  - [ ] Government yellow (#FFC107) meets contrast requirements

- [ ] **Text Size**: Text can be resized up to 200% without loss of functionality
  - [ ] Layout doesn't break at 200% zoom
  - [ ] No horizontal scrolling at 200% zoom
  - [ ] All content remains accessible

### 2. Operable (Interface components must be operable)

#### 2.1 Keyboard Accessible
- [ ] **Keyboard Navigation**: All functionality available via keyboard
  - [ ] All interactive elements are focusable
  - [ ] Tab order is logical and intuitive
  - [ ] No keyboard traps
  - [ ] Focus indicators are visible

- [ ] **Keyboard Focus**: Focus management is proper
  - [ ] Focus moves to modal when opened
  - [ ] Focus returns to trigger when modal closes
  - [ ] Skip links available for long pages
  - [ ] Focus is visible on all elements

#### 2.2 Time Limits
- [ ] **Timeouts**: Users have enough time to read and use content
  - [ ] Users can disable timeouts
  - [ ] Users can extend time limits
  - [ ] Warning before timeout
  - [ ] 20+ seconds minimum for timeouts

#### 2.3 Seizures and Physical Reactions
- [ ] **Flashing**: No content flashes more than 3 times per second
  - [ ] No flashing content larger than 25% of screen
  - [ ] MC videos don't contain seizure-inducing content
  - [ ] Loading animations are safe

#### 2.4 Navigable
- [ ] **Navigation**: Users can navigate to find content
  - ] Page titles are descriptive
  - [ ] Breadcrumbs available for complex navigation
  - [ ] Multiple ways to navigate to important pages
  - [ ] Search functionality is accessible

- [ ] **Headings**: Headings and labels describe topic
  - [ ] Heading structure is logical
  - [ ] Section headings are descriptive
  - [ ] Form field labels are clear
  - [ ] Page headings are unique

#### 2.5 Input Modalities
- [ ] **Touch**: Touch targets are at least 48x48px
  - [ ] Buttons meet minimum touch target size
  - [ ] Links have adequate spacing
  - [ ] Touch targets don't overlap
  - [ ] Mobile-friendly touch targets

- [ ] **Device Independence**: Functionality works on different devices
  - [ ] No device-specific gestures required
  - [ ] Mouse events have keyboard equivalents
  - [ ] Touch events have keyboard equivalents
  - [ ] Voice control support considered

### 3. Understandable (Information and UI operation must be understandable)

#### 3.1 Readable
- [ ] **Language**: Language of page is programmatically determined
  - [ ] `lang="vi"` attribute on HTML element
  - [ ] Language changes are marked up
  - [ ] Vietnamese characters display correctly
  - [ ] Font supports Vietnamese diacritics

- [ ] **Reading Level**: Text content is readable and understandable
  - [ ] Legal content explained in simple terms
  - [ ] Technical terms have explanations
  - [ ] Abbreviations are defined
  - [ ] Reading level appropriate for elderly users

- [ ] **Predictable**: Functionality is predictable
  - [ ] Navigation is consistent across pages
  - [ ] Component behavior is consistent
  - [ ] Forms behave as expected
  - [ ] Links don't surprise users

- [ ] **Input Assistance**: Users can avoid and correct mistakes
  - [ ] Form validation is clear and helpful
  - [ ] Error messages are descriptive
  - [ ] Suggestions for correction provided
  - [ ] Confirmation for destructive actions

#### 3.2 Input Assistance
- [ ] **Error Identification**: Errors are clearly identified
  - [ ] Error messages are descriptive
  - [ ] Errors are programmatically associated with fields
  - [ ] Visual indicators for errors
  - [ ] Screen reader announcements for errors

- [ ] **Labels**: Instructions and labels are provided
  - [ ] All form fields have labels
  - [ ] Labels are programmatically associated
  - [ ] Instructions are provided when needed
  - [ ] Required fields are clearly marked

- [ ] **Error Prevention**: Errors are prevented where possible
  - [ ] Confirmation for destructive actions
  - [ ] Data validation before submission
  - [ ] Reversible actions where possible
  - [ ] Clear indication of consequences

### 4. Robust (Content must be robust enough for various assistive technologies)

#### 4.1 Compatible
- [ ] **Markup**: Content works with current and future assistive technologies
  - [ ] Valid HTML5 markup
  - [ ] Proper ARIA usage
  - [ ] Custom components have proper ARIA
  - [ ] No deprecated HTML elements

- [ ] **Assistive Technology**: Compatible with screen readers and other AT
  - [ ] Tested with NVDA/JAWS
  - [ ] Tested with VoiceOver
  - [ ] Tested with mobile screen readers
  - [ ] Keyboard navigation works with AT

## Vietnamese Language Specific Requirements

### 1. Character Support
- [ ] **Unicode**: Proper UTF-8 encoding
- [ ] **Diacritics**: All Vietnamese characters display correctly
- [ ] **Font**: Roboto font supports Vietnamese characters
- [ ] **Input**: Vietnamese input methods work properly

### 2. Reading Support
- [ ] **Font Size**: Minimum 16px for Vietnamese text
- [ ] **Line Height**: 1.5 for better readability
- [ ] **Spacing**: Adequate spacing between words
- [ ] **Direction**: Left-to-right text direction

### 3. Cultural Considerations
- [ ] **Terminology**: Legal terms explained in Vietnamese
- [ ] **Formality**: Appropriate formal language
- [ ] **Context**: Cultural context considered
- [ ] **Simplicity**: Complex legal concepts simplified

## Government Website Requirements

### 1. Branding Compliance
- [ ] **Colors**: Government color scheme used correctly
- [ ] **Logo**: Official logos used properly
- [ ] **Typography**: Government typography standards
- [ ] **Layout**: Government layout guidelines

### 2. Elderly User Support
- [ ] **Font Size**: Large fonts available (18px+)
- [ ] **Contrast**: High contrast mode available
- [ ] **Simplicity**: Simple, clear interface
- [ ] **Help**: Help text available for complex features

### 3. Security and Privacy
- [ ] **Privacy**: Privacy policy accessible
- [ ] **Security**: Security information available
- [ ] **Data**: Data handling explained
- [ ] **Consent**: Clear consent mechanisms

## Testing Checklist

### 1. Automated Testing
- [ ] **Axe**: Automated accessibility testing
- [ ] **Lighthouse**: Performance and accessibility
- [ ] **ESLint**: Accessibility linting rules
- [ ] **TypeScript**: Type safety for accessibility

### 2. Manual Testing
- [ ] **Keyboard**: Full keyboard navigation test
- [ ] **Screen Reader**: Screen reader testing
- [ ] **Zoom**: 200% zoom testing
- [ ] **Mobile**: Mobile accessibility testing

### 3. User Testing
- [ ] **Elderly Users**: Testing with elderly users
- [ ] **Screen Reader Users**: Testing with AT users
- [ ] **Vietnamese Users**: Testing with Vietnamese speakers
- [ ] **Government Staff**: Testing with target users

## Documentation Requirements

### 1. Accessibility Statement
- [ ] **Statement**: Clear accessibility statement
- [ ] **Contact**: Contact information for accessibility issues
- [ ] **Feedback**: Mechanism for accessibility feedback
- [ ] **Updates**: Regular updates to accessibility features

### 2. Developer Documentation
- [ ] **Guidelines**: Accessibility development guidelines
- [ ] **Components**: Accessible component documentation
- [ ] **Testing**: Accessibility testing procedures
- [ ] **Training**: Accessibility training materials

## Compliance Verification

### 1. Legal Requirements
- [ ] **Vietnamese Law**: Compliance with Vietnamese accessibility laws
- [ ] **Government Standards**: Government web accessibility standards
- [ ] **International Standards**: WCAG 2.1 AA compliance
- [ ] **Industry Best Practices**: Industry accessibility standards

### 2. Regular Audits
- [ ] **Quarterly**: Quarterly accessibility audits
- [ ] **Annual**: Annual comprehensive review
- [ ] **Updates**: Audit after major updates
- [ ] **Feedback**: Audit based on user feedback

---

**Note**: This checklist should be used throughout the development process. Mark items as complete only after thorough testing and verification.
