import apiClient from './apiClient';

export const courseService = {
  list: async () => {
    const response = await apiClient.get('/courses');
    return response.data;
  },

  getBySlug: async (slug) => {
    const response = await apiClient.get(`/courses/${slug}`);
    return response.data;
  },

  getLessons: async (slug) => {
    const response = await apiClient.get(`/courses/${slug}/lessons`);
    return response.data;
  },
};
