import apiClient from './apiClient';

export const resumeService = {
  analyze: async (file) => {
    const formData = new FormData();
    formData.append('file', file);
    const response = await apiClient.post('/resume/analyze', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
    return response.data;
  },

  getHistory: async () => {
    const response = await apiClient.get('/resume/history');
    return response.data;
  },

  getById: async (id) => {
    const response = await apiClient.get(`/resume/${id}`);
    return response.data;
  },
};
