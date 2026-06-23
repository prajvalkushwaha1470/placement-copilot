import apiClient from './apiClient';

export const interviewService = {
  start: async (data) => {
    const response = await apiClient.post('/interview/start', data);
    return response.data;
  },

  submitAnswer: async (interviewId, answer) => {
    const response = await apiClient.post(`/interview/${interviewId}/answer`, { answer });
    return response.data;
  },

  getById: async (id) => {
    const response = await apiClient.get(`/interview/${id}`);
    return response.data;
  },

  getHistory: async () => {
    const response = await apiClient.get('/interview/history');
    return response.data;
  },
};
