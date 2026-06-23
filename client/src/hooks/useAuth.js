import { useEffect, useState } from 'react';
import { authService } from '../services/authService';
import { clearAuthData, getStoredUser, setAuthData } from '../utils/auth';

export function useAuth() {
  const [user, setUser] = useState(getStoredUser());
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const token = localStorage.getItem('token');
    if (!token) {
      setLoading(false);
      return;
    }

    authService
      .getMe()
      .then((profile) => {
        setUser(profile);
        localStorage.setItem('user', JSON.stringify(profile));
      })
      .catch(() => {
        clearAuthData();
        setUser(null);
      })
      .finally(() => setLoading(false));
  }, []);

  const login = async (credentials) => {
    const data = await authService.login(credentials);
    setAuthData(data.access_token, data.user);
    setUser(data.user);
    return data;
  };

  const signup = async (payload) => {
    const data = await authService.signup(payload);
    setAuthData(data.access_token, data.user);
    setUser(data.user);
    return data;
  };

  const logout = () => {
    clearAuthData();
    setUser(null);
  };

  return { user, loading, login, signup, logout, isAuthenticated: Boolean(user) };
}
