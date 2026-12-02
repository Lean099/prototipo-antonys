import axios from 'axios';
import { useState } from 'react';
import { useModalStore } from '../../store/useModalStore';

const ModalForgotPassword = () => {
  const API_URL = import.meta.env.VITE_API_URL;

  const [email, setEmail] = useState('');
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState('');
  const [error, setError] = useState('');

  const activeModal = useModalStore((state) => state.activeModal);
  const openModal = useModalStore((state) => state.openModal);
  const closeModal = useModalStore((state) => state.closeModal);

  const handleSubmit = async (e) => {
    e.preventDefault();

    setError('');
    setMessage('');

    try {
      setLoading(true);

      const response = await axios.post(`${API_URL}/auth/forgot-password`, { email });

      setMessage(response.data.message);
    } catch (error) {
      console.error('Error al solicitar recuperación:', error);

      setError('No se pudo procesar la solicitud. Intentá nuevamente.');
    } finally {
      setLoading(false);
    }
  };

  const handleClose = () => {
    setEmail('');
    setMessage('');
    setError('');
    closeModal();
  };

  return (
    <dialog className={`modal ${activeModal === 'forgotPassword' ? 'modal-open' : ''}`}>
      <div className="modal-box max-w-md">
        <button type="button" onClick={handleClose} className="btn btn-sm btn-circle btn-ghost absolute right-2 top-2">
          ✕
        </button>

        <h3 className="font-bold text-xl text-center mb-4">Recuperar contraseña</h3>

        <p className="text-sm text-center mb-6">
          Ingresá el correo electrónico asociado a tu cuenta y te enviaremos un enlace para restablecer tu contraseña.
        </p>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="label mb-2">Correo electrónico</label>

            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
              placeholder="mail@site.com"
              className="input input-bordered w-full"
            />
          </div>

          {error && <p className="text-error text-sm">{error}</p>}

          {message && <div className="alert alert-success text-sm">{message}</div>}

          <button type="submit" disabled={loading || !!message} className="btn btn-primary w-full">
            {loading ? 'Enviando...' : 'Enviar enlace'}
          </button>
        </form>

        <div className="text-center mt-4">
          <button type="button" onClick={() => openModal('login')} className="btn btn-link btn-sm text-base-content">
            Volver a iniciar sesión
          </button>
        </div>
      </div>
    </dialog>
  );
};

export default ModalForgotPassword;
