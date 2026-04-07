import React, { useState } from 'react';
import { Button, Card, Typography, Space } from 'antd';

const { Title, Text } = Typography;

// Government color palette
const colors = {
  primary: '#C41E3A',      // Government Red
  secondary: '#FFC107',   // Government Yellow
  dark: '#1A237E',        // Official Blue
  light: '#F5F5F5',       // Background
  text: '#424242'         // Text color
};

// Props interface for TypeScript
interface LegalDocumentCardProps {
  title: string;
  description: string;
  documentNumber: string;
  issueDate: string;
  status: 'active' | 'pending' | 'archived';
  onView?: () => void;
  onDownload?: () => void;
}

/**
 * Legal Document Card Component
 * 
 * Gold Standard example following government branding and accessibility requirements
 * 
 * Features:
 * - Government color scheme compliance
 * - WCAG 2.1 AA accessibility
 * - Vietnamese language support
 * - Mobile-responsive design
 * - TypeScript type safety
 * - Semantic HTML structure
 */
export const LegalDocumentCard: React.FC<LegalDocumentCardProps> = ({
  title,
  description,
  documentNumber,
  issueDate,
  status,
  onView,
  onDownload
}) => {
  const [isLoading, setIsLoading] = useState(false);

  // Status badge configuration
  const statusConfig = {
    active: { color: '#52c41a', text: 'Hoat dô?ng' },
    pending: { color: '#faad14', text: 'Dang xû ly' },
    archived: { color: '#8c8c8c', text: 'Luu trû' }
  };

  const currentStatus = statusConfig[status];

  // Handle view action
  const handleView = async () => {
    setIsLoading(true);
    try {
      await onView?.();
    } catch (error) {
      console.error('Error viewing document:', error);
    } finally {
      setIsLoading(false);
    }
  };

  // Handle download action
  const handleDownload = async () => {
    setIsLoading(true);
    try {
      await onDownload?.();
    } catch (error) {
      console.error('Error downloading document:', error);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <Card
      className="legal-document-card"
      style={{
        backgroundColor: colors.light,
        borderColor: colors.primary,
        borderWidth: 2,
        borderRadius: 8,
        boxShadow: '0 2px 8px rgba(0, 0, 0, 0.1)',
        transition: 'all 0.3s ease'
      }}
      hoverable
      aria-label={`Tài liê?u pháp luâât: ${title}`}
    >
      {/* Header with document info */}
      <Card.Meta
        title={
          <Title 
            level={4} 
            style={{ 
              color: colors.primary,
              margin: 0,
              fontSize: '18px',
              fontWeight: 'bold'
            }}
          >
            {title}
          </Title>
        }
        description={
          <Space direction="vertical" size="small" style={{ width: '100%' }}>
            {/* Document number */}
            <Text 
              style={{ 
                color: colors.dark,
                fontSize: '14px',
                fontWeight: 500
              }}
            >
              Sô?: {documentNumber}
            </Text>
            
            {/* Issue date */}
            <Text 
              style={{ 
                color: colors.text,
                fontSize: '14px'
              }}
            >
              Ngày ban hành: {issueDate}
            </Text>
            
            {/* Status badge */}
            <span
              style={{
                backgroundColor: currentStatus.color,
                color: 'white',
                padding: '4px 8px',
                borderRadius: '12px',
                fontSize: '12px',
                fontWeight: 500,
                display: 'inline-block'
              }}
              aria-label={`Trang thái: ${currentStatus.text}`}
            >
              {currentStatus.text}
            </span>
          </Space>
        }
      />

      {/* Description */}
      <div style={{ margin: '16px 0' }}>
        <Text 
          style={{ 
            color: colors.text,
            fontSize: '16px',
            lineHeight: 1.5
          }}
        >
          {description}
        </Text>
      </div>

      {/* Action buttons */}
      <Space 
        direction="horizontal" 
        size="middle" 
        style={{ width: '100%', justifyContent: 'flex-end' }}
      >
        <Button
          type="default"
          onClick={handleView}
          loading={isLoading}
          disabled={isLoading}
          style={{
            backgroundColor: 'transparent',
            borderColor: colors.primary,
            color: colors.primary,
            fontSize: '16px',
            height: '40px',
            minWidth: '100px',
            borderRadius: '6px'
          }}
          aria-label="Xem chi tiêt tài liê?u"
        >
          Xem
        </Button>

        <Button
          type="primary"
          onClick={handleDownload}
          loading={isLoading}
          disabled={isLoading}
          style={{
            backgroundColor: colors.primary,
            borderColor: colors.primary,
            fontSize: '16px',
            height: '40px',
            minWidth: '120px',
            borderRadius: '6px'
          }}
          aria-label="Tai xuô?ng tài liê?u"
        >
          Tai xuô?ng
        </Button>
      </Space>

      {/* Loading overlay */}
      {isLoading && (
        <div
          style={{
            position: 'absolute',
            top: 0,
            left: 0,
            right: 0,
            bottom: 0,
            backgroundColor: 'rgba(255, 255, 255, 0.8)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            borderRadius: '8px',
            zIndex: 1
          }}
          aria-label="Dang ta?i"
        >
          <div style={{ textAlign: 'center' }}>
            <div 
              style={{
                border: '2px solid ' + colors.primary,
                borderTop: '2px solid transparent',
                borderRadius: '50%',
                width: '24px',
                height: '24px',
                animation: 'spin 1s linear infinite',
                margin: '0 auto 8px'
              }}
            />
            <Text style={{ color: colors.primary, fontSize: '14px' }}>
              Dang xû ly...
            </Text>
          </div>
        </div>
      )}

      {/* CSS for animations */}
      <style jsx>{`
        @keyframes spin {
          0% { transform: rotate(0deg); }
          100% { transform: rotate(360deg); }
        }
        
        .legal-document-card:hover {
          transform: translateY(-2px);
          box-shadow: 0 4px 16px rgba(0, 0, 0, 0.15);
        }
        
        @media (max-width: 768px) {
          .legal-document-card {
            margin: 8px;
          }
          
          .legal-document-card .ant-space-item {
            font-size: 14px;
          }
        }
      `}</style>
    </Card>
  );
};

export default LegalDocumentCard;
