import axios from 'axios';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { API_CONFIG, getApiUrl } from '../config/api';

// Create axios instance
const apiClient = axios.create({
  baseURL: `${API_CONFIG.BASE_URL}${API_CONFIG.API_VERSION}`,
  timeout: API_CONFIG.TIMEOUT,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor - Add auth token
apiClient.interceptors.request.use(
  async (config) => {
    const token = await AsyncStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor - Handle errors
apiClient.interceptors.response.use(
  (response) => response,
  async (error) => {
    if (error.response?.status === 401) {
      // Token expired or invalid - clear storage
      await AsyncStorage.multiRemove(['token', 'user']);
    }
    return Promise.reject(error);
  }
);

// API Methods
export const api = {
  // Auth
  signup: (data) => apiClient.post('/auth/signup', data),
  login: (data) => apiClient.post('/auth/login', data),
  
  // User
  getProfile: () => apiClient.get('/users/me'),
  updateProfile: (data) => apiClient.put('/users/me', data),
  deleteAccount: () => apiClient.delete('/users/me'),
  
  // Todos
  getTodos: (params) => apiClient.get('/todos', { params }),
  createTodo: (data) => apiClient.post('/todos', data),
  getTodo: (id) => apiClient.get(`/todos/${id}`),
  updateTodo: (id, data) => apiClient.put(`/todos/${id}`, data),
  deleteTodo: (id) => apiClient.delete(`/todos/${id}`),
  getStats: () => apiClient.get('/todos/stats/summary'),
};

export default apiClient;