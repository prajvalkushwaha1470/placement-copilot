import apiClient from './apiClient';

export const studyPlanService = {
  generate: async (data) => {
    const response = await apiClient.post('/study-plan/generate', data);
    return response.data;
  },

  getHistory: async () => {
    const response = await apiClient.get('/study-plan/history');
    return response.data;
  },

  getById: async (id) => {
    const response = await apiClient.get(`/study-plan/${id}`);
    return response.data;
  },
};
