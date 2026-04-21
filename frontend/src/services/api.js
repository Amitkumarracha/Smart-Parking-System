import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

const apiService = {
  // Health check
  healthCheck: async () => {
    const response = await api.get('/health');
    return response.data;
  },

  // Initialize environment
  initialize: async (agent = 'dqn') => {
    const response = await api.post('/initialize', { agent });
    return response.data;
  },

  // Reset environment
  reset: async () => {
    const response = await api.post('/reset');
    return response.data;
  },

  // Take a step
  step: async () => {
    const response = await api.post('/step');
    return response.data;
  },

  // Switch agent
  switchAgent: async (agent) => {
    const response = await api.post('/agent', { agent });
    return response.data;
  },

  // Get history
  getHistory: async () => {
    const response = await api.get('/history');
    return response.data;
  },

  // Get stats
  getStats: async () => {
    const response = await api.get('/stats');
    return response.data;
  },

  // Get training results
  getTrainingResults: async () => {
    const response = await api.get('/training-results');
    return response.data;
  },

  // Get evaluation results
  getEvaluationResults: async () => {
    const response = await api.get('/evaluation-results');
    return response.data;
  },
};

export default apiService;
