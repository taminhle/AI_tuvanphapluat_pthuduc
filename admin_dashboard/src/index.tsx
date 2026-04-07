import React from 'react';
import ReactDOM from 'react-dom/client';
import { ConfigProvider } from 'antd';
import viVN from 'antd/locale/vi_VN';
import AdminDashboard from './components/AdminDashboard';
import './index.css';

// Configure Ant Design with Vietnamese locale and custom theme
const theme = {
  token: {
    colorPrimary: '#C41E3A',      // Government Red
    colorSecondary: '#FFC107',   // Government Yellow
    colorSuccess: '#52c41a',
    colorWarning: '#faad14',
    colorError: '#ff4d4f',
    colorInfo: '#1890ff',
    borderRadius: 6,
    fontSize: 16,
    fontFamily: 'Roboto, "Segoe UI", Tahoma, Geneva, Verdana, sans-serif',
  },
  components: {
    Button: {
      borderRadius: 6,
      controlHeight: 40,
      fontSize: 16,
    },
    Input: {
      borderRadius: 6,
      controlHeight: 40,
      fontSize: 16,
    },
    Table: {
      borderRadius: 6,
      fontSize: 16,
    },
    Card: {
      borderRadius: 8,
    },
  },
};

const root = ReactDOM.createRoot(
  document.getElementById('root') as HTMLElement
);

root.render(
  <React.StrictMode>
    <ConfigProvider locale={viVN} theme={theme}>
      <AdminDashboard />
    </ConfigProvider>
  </React.StrictMode>
);
