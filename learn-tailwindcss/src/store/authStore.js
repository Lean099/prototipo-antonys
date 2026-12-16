import { create } from 'zustand';
import { persist } from 'zustand/middleware';

const SESSION_DURATION = 60 * 60 * 1000; // 60 minutos

export const useAuthStore = create(
  persist(
    (set) => ({
      user: null,
      token: null,
      expiresAt: null,

      login: (authData) =>
        set({
          user: authData.user,
          token: authData.access_token,
          expiresAt: Date.now() + SESSION_DURATION,
        }),

      logout: () =>
        set({
          user: null,
          token: null,
          expiresAt: null,
        }),
    }),
    {
      name: 'auth-storage',

      onRehydrateStorage: () => (state) => {
        if (state?.expiresAt && Date.now() >= state.expiresAt) {
          state.logout();
        }
      },
    },
  ),
);
