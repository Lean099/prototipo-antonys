import { Navigate, useLocation } from 'react-router-dom';
import { useEffect, useRef } from 'react';
import { useAuthStore } from '../store/authStore';
import { useToastStore } from '../store/toastStore';

const ProtectedRoute = ({ children, allowedRoles = [] }) => {
  const user = useAuthStore((state) => state.user);
  const token = useAuthStore((state) => state.token);
  const showToast = useToastStore((state) => state.showToast);

  const location = useLocation();

  const toastShown = useRef(false);

  const hasAccess = allowedRoles.length === 0 || allowedRoles.includes(user?.role);

  const isEmployeeRestricted = user?.role === 'employee' && location.pathname.startsWith('/admin') && !hasAccess;

  useEffect(() => {
    if (isEmployeeRestricted && !toastShown.current) {
      toastShown.current = true;

      showToast({
        type: 'error',
        message: 'No tenés permisos para acceder a esta sección.',
      });
    }
  }, [isEmployeeRestricted, showToast]);

  // Comprobar autenticación
  if (!user || !token) {
    return <Navigate to="/" replace />;
  }

  // Comprobar permisos
  if (!hasAccess) {
    if (isEmployeeRestricted) {
      return <Navigate to="/admin" replace />;
    }

    return <Navigate to="/" replace />;
  }

  return children;
};

export default ProtectedRoute;
