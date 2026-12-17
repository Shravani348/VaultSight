import axios from 'axios';

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 5000,
});

export const getBackendHealth = async () => {
  const response = await apiClient.get('/health');
  return response.data;
};

export const getDatabaseHealth = async () => {
  const response = await apiClient.get('/health/database');
  return response.data;
};
