import { useToastStore } from '../../store/toastStore';
import { CheckCircle, XCircle, AlertTriangle, Info, X } from 'lucide-react';

const toastConfig = {
  success: {
    icon: CheckCircle,
    color: 'text-success',
  },
  error: {
    icon: XCircle,
    color: 'text-error',
  },
  warning: {
    icon: AlertTriangle,
    color: 'text-warning',
  },
  info: {
    icon: Info,
    color: 'text-info',
  },
};

const ToastContainer = () => {
  const toasts = useToastStore((state) => state.toasts);
  const removeToast = useToastStore((state) => state.removeToast);

  return (
    <div className="toast toast-top toast-end z-[9999]">
      {toasts.map((toast) => {
        const config = toastConfig[toast.type] || toastConfig.info;
        const Icon = config.icon;

        return (
          <div
            key={toast.id}
            className="alert bg-base-100 shadow-lg border border-base-300 flex items-center gap-3 min-w-[280px] max-w-[400px]"
          >
            <Icon className={`${config.color} shrink-0`} size={22} />

            <span className="flex-1 text-sm">{toast.message}</span>

            <button
              onClick={() => removeToast(toast.id)}
              className="btn btn-ghost btn-xs btn-circle"
              aria-label="Cerrar notificación"
            >
              <X size={16} />
            </button>
          </div>
        );
      })}
    </div>
  );
};

export default ToastContainer;
