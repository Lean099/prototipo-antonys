import { useState } from 'react';
import { useSearchParams } from 'react-router-dom';
import axios from 'axios';
import { useModalStore } from '../../store/useModalStore';

const ResetPassword = () => {
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [error, setError] = useState('');
  const [searchParams] = useSearchParams();
  const token = searchParams.get('token');
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState('');
  const API_URL = import.meta.env.VITE_API_URL;
  const openModal = useModalStore((state) => state.openModal);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setSuccess('');

    if (!password || !confirmPassword) {
      setError('Completá ambos campos.');
      return;
    }

    if (password.length < 6) {
      setError('La contraseña debe tener al menos 6 caracteres.');
      return;
    }

    if (password !== confirmPassword) {
      setError('Las contraseñas no coinciden.');
      return;
    }

    try {
      setLoading(true);

      await axios.post(`${API_URL}/auth/reset-password`, {
        token,
        new_password: password,
      });

      setSuccess('¡Tu contraseña fue restablecida correctamente!');
      setPassword('');
      setConfirmPassword('');
    } catch (error) {
      console.error('Error al restablecer la contraseña:', error);

      setError(
        error.response?.data?.detail || 'No se pudo restablecer la contraseña. Intentá solicitar un nuevo enlace.',
      );
    } finally {
      setLoading(false);
    }
  };

  if (!token) {
    return (
      <main className="container mx-auto px-4 py-10">
        <div className="mx-auto max-w-md">
          <h1 className="text-2xl font-bold">Enlace inválido</h1>

          <p className="mt-2">
            No encontramos un token de recuperación en el enlace. Solicitá uno nuevo para restablecer tu contraseña.
          </p>
        </div>
      </main>
    );
  }

  return (
    <main className="container mx-auto px-4 py-10">
      <div className="mx-auto max-w-md">
        <h1 className="text-2xl font-bold">Restablecer contraseña</h1>

        <p className="mt-2 mb-6">Ingresá tu nueva contraseña para recuperar el acceso a tu cuenta.</p>

        <form onSubmit={handleSubmit} className="flex flex-col gap-4">
          <div>
            <label className="label">Nueva contraseña</label>
            <input
              type="password"
              className="input input-bordered w-full"
              placeholder="Ingresá tu nueva contraseña"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
            />
          </div>

          <div>
            <label className="label">Confirmar contraseña</label>
            <input
              type="password"
              className="input input-bordered w-full"
              placeholder="Repetí tu nueva contraseña"
              value={confirmPassword}
              onChange={(e) => setConfirmPassword(e.target.value)}
            />
          </div>

          {error && <p className="text-error text-sm">{error}</p>}

          {success && <div className="alert alert-success text-sm">{success}</div>}

          {success && (
            <button type="button" onClick={() => openModal('login')} className="btn btn-outline w-full mt-3">
              Ir a iniciar sesión
            </button>
          )}

          <button type="submit" disabled={loading || !!success} className="btn btn-primary w-full">
            {loading ? 'Restableciendo...' : 'Restablecer contraseña'}
          </button>
        </form>
      </div>
    </main>
  );
};

export default ResetPassword;
