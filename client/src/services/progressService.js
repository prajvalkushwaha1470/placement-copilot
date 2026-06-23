import apiClient from './apiClient';

export const progressService = {
  getDashboard: async () => {
    const response = await apiClient.get('/progress/dashboard');
    return response.data;
  },
};
