import apiClient from './apiClient';

export const authService = {
  signup: async (data) => {
    const response = await apiClient.post('/auth/signup', data);
    return response.data;
  },

  login: async (data) => {
    const response = await apiClient.post('/auth/login', data);
    return response.data;
  },

  getMe: async () => {
    const response = await apiClient.get('/auth/me');
    return response.data;
  },
};
