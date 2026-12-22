import apiClient from './apiClient';

export const learningService = {
  createSession: async (data) => {
    const response = await apiClient.post('/learning/session', data);
    return response.data;
  },

  sendMessage: async (sessionId, content) => {
    const response = await apiClient.post(`/learning/session/${sessionId}/message`, {
      content,
    });
    return response.data;
  },

  getSession: async (sessionId) => {
    const response = await apiClient.get(`/learning/session/${sessionId}`);
    return response.data;
  },
};
