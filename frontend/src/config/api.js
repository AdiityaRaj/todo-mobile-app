// API Configuration
// IMPORTANT: Replace with your backend URL
// For local testing: use your computer's IP address (not localhost)
// Example: http://192.168.1.100:8000
// For production: use your deployed backend URL

export const API_CONFIG = {
  BASE_URL: 'http://10.192.150.1:8000',  // Replace with your IP
  API_VERSION: '/api/v1',
  TIMEOUT: 30000,
};

// Get full API URL
export const getApiUrl = (endpoint) => {
  return `${API_CONFIG.BASE_URL}${API_CONFIG.API_VERSION}${endpoint}`;
};

// API Endpoints
export const API_ENDPOINTS = {
  // Auth
  SIGNUP: '/auth/signup',
  LOGIN: '/auth/login',
  
  // User
  GET_PROFILE: '/users/me',
  UPDATE_PROFILE: '/users/me',
  DELETE_ACCOUNT: '/users/me',
  
  // Todos
  GET_TODOS: '/todos',
  CREATE_TODO: '/todos',
  GET_TODO: (id) => `/todos/${id}`,
  UPDATE_TODO: (id) => `/todos/${id}`,
  DELETE_TODO: (id) => `/todos/${id}`,
  GET_STATS: '/todos/stats/summary',
};