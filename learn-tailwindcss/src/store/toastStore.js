import { create } from 'zustand';

export const useToastStore = create((set) => ({
  toasts: [],

  showToast: ({ type = 'info', message, duration = 3000 }) => {
    const id = Date.now() + Math.random();

    set((state) => ({
      toasts: [...state.toasts, { id, type, message }],
    }));

    setTimeout(() => {
      set((state) => ({
        toasts: state.toasts.filter((toast) => toast.id !== id),
      }));
    }, duration);
  },

  removeToast: (id) =>
    set((state) => ({
      toasts: state.toasts.filter((toast) => toast.id !== id),
    })),
}));
