import apiClient from './apiClient';

export const lessonService = {
  getById: async (id) => {
    const response = await apiClient.get(`/lessons/${id}`);
    return response.data;
  },

  updateProgress: async (id, data) => {
    const response = await apiClient.post(`/lessons/${id}/progress`, data);
    return response.data;
  },

  getExercises: async (id) => {
    const response = await apiClient.get(`/lessons/${id}/exercises`);
    return response.data;
  },

  submitExercise: async (lessonId, exerciseId, answer) => {
    const response = await apiClient.post(
      `/lessons/${lessonId}/exercises/${exerciseId}/submit`,
      { answer }
    );
    return response.data;
  },
};
