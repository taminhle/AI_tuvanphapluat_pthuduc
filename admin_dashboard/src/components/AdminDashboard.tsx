import React, { useState, useCallback } from 'react';
import { Upload, Button, Card, Table, Modal, Form, Input, message, Space, Progress } from 'antd';
import { InboxOutlined, DeleteOutlined, EyeOutlined, PlusOutlined } from '@ant-design/icons';
import axios from 'axios';
import './AdminDashboard.css';

const { Dragger } = Upload;
const { TextArea } = Input;

const AdminDashboard = () => {
  const [documents, setDocuments] = useState([]);
  const [uploading, setUploading] = useState(false);
  const [uploadProgress, setUploadProgress] = useState(0);
  const [mcModalVisible, setMcModalVisible] = useState(false);
  const [avatars, setAvatars] = useState([]);
  const [apiKey, setApiKey] = useState('');
  const [form] = Form.useForm();

  // Government color scheme
  const colors = {
    primary: '#C41E3A',
    secondary: '#FFC107',
    dark: '#1A237E',
    light: '#F5F5F5'
  };

  // Fetch documents on component mount
  React.useEffect(() => {
    fetchDocuments();
    fetchAvatars();
  }, []);

  const fetchDocuments = async () => {
    try {
      const response = await axios.get('/api/documents');
      setDocuments(response.data);
    } catch (error) {
      message.error('Không thê? ta?i danh sách tài liê?u');
    }
  };

  const fetchAvatars = async () => {
    try {
      const response = await axios.get('/api/avatars');
      setAvatars(response.data);
    } catch (error) {
      message.error('Không thê? ta?i danh sách MC');
    }
  };

  const uploadProps = {
    name: 'file',
    multiple: false,
    accept: '.pdf',
    beforeUpload: (file) => {
      const isPDF = file.type === 'application/pdf';
      if (!isPDF) {
        message.error('Chi? ta?i lên file PDF!');
        return false;
      }
      return false; // Prevent automatic upload
    },
    onChange: (info) => {
      const { file } = info;
      if (file.status === 'done') {
        message.success(`${file.name} ta?i lên thành công`);
      }
    },
    onDrop: (e) => {
      console.log('Dropped files', e.dataTransfer.files);
    },
  };

  const handleUpload = async (file) => {
    const formData = new FormData();
    formData.append('file', file);

    setUploading(true);
    setUploadProgress(0);

    try {
      const response = await axios.post('/api/upload-law-document', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
        onUploadProgress: (progressEvent) => {
          const percentCompleted = Math.round(
            (progressEvent.loaded * 100) / progressEvent.total
          );
          setUploadProgress(percentCompleted);
        },
      });

      if (response.data.status === 'success') {
        message.success('Tài liê?u ã du?c xû ly và thêm vào hê thô?ng');
        fetchDocuments();
      } else {
        message.error(response.data.message || 'Lõi khi xû ly tài liê?u');
      }
    } catch (error) {
      message.error('Lõi khi ta?i tài liê?u lên');
    } finally {
      setUploading(false);
      setUploadProgress(0);
    }
  };

  const handleDeleteDocument = async (documentName) => {
    try {
      await axios.delete(`/api/documents/${documentName}`);
      message.success('Tài liê?u ã du?c xóa');
      fetchDocuments();
    } catch (error) {
      message.error('Lõi khi xóa tài liê?u');
    }
  };

  const handleCreateAvatar = async (values) => {
    try {
      const formData = new FormData();
      formData.append('name', values.name);
      formData.append('image', values.image.file);

      const response = await axios.post('/api/avatars', formData);
      
      if (response.data.status === 'success') {
        message.success('MC ã du?c ta?o thành công');
        setMcModalVisible(false);
        form.resetFields();
        fetchAvatars();
      } else {
        message.error(response.data.message || 'Lõi khi ta?o MC');
      }
    } catch (error) {
      message.error('Lõi khi ta?o MC');
    }
  };

  const handleDeleteAvatar = async (avatarId) => {
    try {
      await axios.delete(`/api/avatars/${avatarId}`);
      message.success('MC ã du?c xóa');
      fetchAvatars();
    } catch (error) {
      message.error('Lõi khi xóa MC');
    }
  };

  const columns = [
    {
      title: 'Tên tài liê?u',
      dataIndex: 'name',
      key: 'name',
      render: (text) => <span style={{ fontWeight: 500 }}>{text}</span>,
    },
    {
      title: 'Ngày ta?i',
      dataIndex: 'uploadDate',
      key: 'uploadDate',
      render: (date) => new Date(date).toLocaleDateString('vi-VN'),
    },
    {
      title: 'Trang thái',
      dataIndex: 'status',
      key: 'status',
      render: (status) => (
        <span 
          style={{ 
            color: status === 'active' ? '#52c41a' : '#faad14',
            fontWeight: 500
          }}
        >
          {status === 'active' ? 'Hoat dô?ng' : 'Dang xû ly'}
        </span>
      ),
    },
    {
      title: 'Ha?nh dô?ng',
      key: 'actions',
      render: (_, record) => (
        <Space>
          <Button 
            type="text" 
            icon={<EyeOutlined />}
            onClick={() => window.open(`/api/documents/${record.name}/preview`, '_blank')}
          >
            Xem
          </Button>
          <Button 
            type="text" 
            danger 
            icon={<DeleteOutlined />}
            onClick={() => handleDeleteDocument(record.name)}
          >
            Xóa
          </Button>
        </Space>
      ),
    },
  ];

  const avatarColumns = [
    {
      title: 'Tên MC',
      dataIndex: 'name',
      key: 'name',
    },
    {
      title: 'Avatar',
      dataIndex: 'imageUrl',
      key: 'imageUrl',
      render: (url) => (
        <img 
          src={url} 
          alt="Avatar" 
          style={{ width: 50, height: 50, borderRadius: '50%', objectFit: 'cover' }}
        />
      ),
    },
    {
      title: 'Trang thái',
      dataIndex: 'status',
      key: 'status',
      render: (status) => (
        <span style={{ color: status === 'active' ? '#52c41a' : '#faad14' }}>
          {status === 'active' ? 'Hoat dô?ng' : 'Dang xû ly'}
        </span>
      ),
    },
    {
      title: 'Ha?nh dô?ng',
      key: 'actions',
      render: (_, record) => (
        <Space>
          <Button 
            type="text" 
            danger 
            icon={<DeleteOutlined />}
            onClick={() => handleDeleteAvatar(record.id)}
          >
            Xóa
          </Button>
        </Space>
      ),
    },
  ];

  return (
    <div className="admin-dashboard" style={{ backgroundColor: colors.light, minHeight: '100vh' }}>
      <header className="dashboard-header" style={{ backgroundColor: colors.primary }}>
        <div className="header-content">
          <h2 style={{ color: '#1A237E', marginBottom: 24 }}>
            Hê Thô?ng Tâ Vâ'n Pháp Luâ?t AI - Phû?ng Thû Ðûc
          </h2>
          <p style={{ color: 'white', margin: '8px 0 0 0', opacity: 0.9 }}>
            Trang Quan Tri Hê Thô?ng
          </p>
        </div>
      </header>

      <main className="dashboard-main" style={{ padding: '24px', maxWidth: '1200px', margin: '0 auto' }}>
        {/* Upload Section */}
        <Card 
          title="Ta?i Lên Vân Bân Pháp Luâ?t" 
          style={{ marginBottom: '24px', borderRadius: '8px' }}
          headStyle={{ backgroundColor: colors.primary, color: 'white' }}
        >
          <Dragger 
            {...uploadProps}
            style={{ 
              backgroundColor: colors.light, 
              borderColor: colors.secondary,
              padding: '40px 20px'
            }}
          >
            <p className="ant-upload-drag-icon">
              <InboxOutlined style={{ fontSize: '48px', color: colors.secondary }} />
            </p>
            <p className="ant-upload-text" style={{ fontSize: '16px', fontWeight: 500 }}>
              Keo thâ file PDF vào hoâc nhâp chuôt ta?i lên
            </p>
            <p className="ant-upload-hint" style={{ fontSize: '14px' }}>
              Chi? nhâ?n file PDF. Không du?c vuô?t qua 50MB.
            </p>
          </Dragger>

          {uploading && (
            <div style={{ marginTop: '16px' }}>
              <Progress 
                percent={uploadProgress} 
                status="active"
                strokeColor={colors.primary}
              />
              <p style={{ textAlign: 'center', marginTop: '8px', color: colors.primary }}>
                Dang ta?i và xû ly tài liê?u...
              </p>
            </div>
          )}

          <div style={{ marginTop: '16px', textAlign: 'center' }}>
            <Button
              type="primary"
              size="large"
              icon={<Upload />}
              onClick={() => {
                const fileInput = document.createElement('input');
                fileInput.type = 'file';
                fileInput.accept = '.pdf';
                fileInput.onchange = (e) => {
                  if (e.target.files[0]) {
                    handleUpload(e.target.files[0]);
                  }
                };
                fileInput.click();
              }}
              disabled={uploading}
              style={{ 
                backgroundColor: colors.primary, 
                borderColor: colors.primary,
                fontSize: '16px',
                height: '48px',
                padding: '0 24px'
              }}
            >
              Chôn File Ta?i Lên
            </Button>
          </div>
        </Card>

        {/* Documents Table */}
        <Card 
          title="Danh Sách Vân Bân Pháp Luâ?t" 
          style={{ marginBottom: '24px', borderRadius: '8px' }}
          headStyle={{ backgroundColor: colors.primary, color: 'white' }}
        >
          <Table 
            columns={columns} 
            dataSource={documents} 
            rowKey="name"
            pagination={{ pageSize: 10 }}
            style={{ fontSize: '16px' }}
          />
        </Card>

        {/* MC Management */}
        <Card 
          title="Quan Tri MC Ao" 
          style={{ marginBottom: '24px', borderRadius: '8px' }}
          headStyle={{ backgroundColor: colors.primary, color: 'white' }}
          extra={
            <Button
              type="primary"
              icon={<PlusOutlined />}
              onClick={() => setMcModalVisible(true)}
              style={{ backgroundColor: colors.secondary, borderColor: colors.secondary }}
            >
              Ta?o MC Môi
            </Button>
          }
        >
          <Table 
            columns={avatarColumns} 
            dataSource={avatars} 
            rowKey="id"
            pagination={{ pageSize: 5 }}
          />
        </Card>

        {/* API Key Configuration */}
        <Card 
          title="Câu Hình API" 
          style={{ borderRadius: '8px' }}
          headStyle={{ backgroundColor: colors.primary, color: 'white' }}
        >
          <Form layout="vertical">
            <Form.Item label="D-ID API Key">
              <Input.Password
                placeholder="Nhâp D-ID API Key"
                value={apiKey}
                onChange={(e) => setApiKey(e.target.value)}
                style={{ fontSize: '16px' }}
              />
            </Form.Item>
            <Form.Item>
              <Button
                type="primary"
                style={{ backgroundColor: colors.primary, borderColor: colors.primary }}
                onClick={() => {
                  // Save API key logic here
                  message.success('API key ã du?c luu');
                }}
              >
                Luu API Key
              </Button>
            </Form.Item>
          </Form>
        </Card>
      </main>

      {/* MC Creation Modal */}
      <Modal
        title="Ta?o MC Môi"
        visible={mcModalVisible}
        onCancel={() => setMcModalVisible(false)}
        onOk={() => form.submit()}
        width={600}
      >
        <Form form={form} onFinish={handleCreateAvatar} layout="vertical">
          <Form.Item
            name="name"
            label="Tên MC"
            rules={[{ required: true, message: 'Vui lòng nhâp tên MC' }]}
          >
            <Input placeholder="Nhâp tên MC" />
          </Form.Item>
          <Form.Item
            name="image"
            label="Avatar MC"
            rules={[{ required: true, message: 'Vui lòng ta?i lên avatar' }]}
          >
            <Upload
              listType="picture-card"
              beforeUpload={() => false}
              maxCount={1}
            >
              <div>
                <PlusOutlined />
                <div style={{ marginTop: 8 }}>Ta?i lên</div>
              </div>
            </Upload>
          </Form.Item>
        </Form>
      </Modal>
    </div>
  );
};

export default AdminDashboard;
