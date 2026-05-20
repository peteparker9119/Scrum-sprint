import axios from 'axios';

const api = axios.create({
  baseURL: '/api',
  headers: { 'Content-Type': 'application/json' },
});

// Attach access token to every request
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

// Auto-refresh on 401
api.interceptors.response.use(
  (res) => res,
  async (err) => {
    const original = err.config;
    if (err.response?.status === 401 && !original._retry) {
      original._retry = true;
      try {
        const refresh = localStorage.getItem('refresh_token');
        if (!refresh) throw new Error('No refresh token');
        const res = await axios.post('/api/auth/refresh/', { refresh });
        localStorage.setItem('access_token', res.data.access);
        original.headers.Authorization = `Bearer ${res.data.access}`;
        return api(original);
      } catch {
        localStorage.clear();
        window.location.href = '/login';
      }
    }
    return Promise.reject(err);
  }
);

export const authAPI = {
  login:          (data) => api.post('/auth/login/', data),
  register:       (data) => api.post('/auth/register/', data),
  refresh:        (data) => api.post('/auth/refresh/', data),
  me:             ()     => api.get('/auth/me/'),
  updateMe:       (data) => api.patch('/auth/me/', data),
  changePassword: (data) => api.post('/auth/change-password/', data),
};

export const userAPI = {
  getAll:  ()         => api.get('/users/'),
  getOne:  (id)       => api.get(`/users/${id}/`),
  update:  (id, data) => api.patch(`/users/${id}/`, data),
  remove:  (id)       => api.delete(`/users/${id}/`),
};

export default api;
