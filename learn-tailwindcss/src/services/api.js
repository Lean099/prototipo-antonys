import axios from 'axios';
import { useAuthStore } from '../store/authStore';
import { useToastStore } from '../store/toastStore';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL,
});

// Endpoints públicos que pueden devolver 401 sin que signifique
// que la sesión actual sea inválida.
const publicAuthEndpoints = ['/auth/login', '/auth/register', '/auth/forgot-password', '/auth/reset-password'];

// Interceptor de petición
api.interceptors.request.use((config) => {
  const token = useAuthStore.getState().token;

  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }

  return config;
});

// Interceptor de respuesta
api.interceptors.response.use(
  (response) => response,
  (error) => {
    const status = error.response?.status;
    const requestUrl = error.config?.url?.split('?')[0] || '';

    const isPublicAuthRequest = publicAuthEndpoints.some((endpoint) => requestUrl.endsWith(endpoint));

    if (status === 401 && !isPublicAuthRequest) {
      const token = useAuthStore.getState().token;

      if (token) {
        useAuthStore.getState().logout();

        useToastStore.getState().showToast({
          type: 'warning',
          message: 'Tu sesión venció o dejó de ser válida. Iniciá sesión nuevamente.',
        });
      }
    }

    return Promise.reject(error);
  },
);

export default api;
