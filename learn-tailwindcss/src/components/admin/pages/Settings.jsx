import { useEffect, useState } from 'react';

import {
  getBusinessSettings,
  updateWorkingDays,
  updateBusinessHours,
  updateDeliveryFee,
} from '../services/businessSettingsService';

const weekDays = [
  { value: 'monday', label: 'Lunes' },
  { value: 'tuesday', label: 'Martes' },
  { value: 'wednesday', label: 'Miércoles' },
  { value: 'thursday', label: 'Jueves' },
  { value: 'friday', label: 'Viernes' },
  { value: 'saturday', label: 'Sábado' },
  { value: 'sunday', label: 'Domingo' },
];

const Settings = () => {
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const [workingDays, setWorkingDays] = useState([]);
  const [savingDays, setSavingDays] = useState(false);
  const [daysMessage, setDaysMessage] = useState(null);

  const [openingTime, setOpeningTime] = useState('');
  const [closingTime, setClosingTime] = useState('');
  const [savingHours, setSavingHours] = useState(false);
  const [hoursMessage, setHoursMessage] = useState(null);

  const [deliveryFee, setDeliveryFeeValue] = useState('');
  const [savingFee, setSavingFee] = useState(false);
  const [feeMessage, setFeeMessage] = useState(null);

  useEffect(() => {
    const fetchSettings = async () => {
      try {
        setLoading(true);
        setError(null);

        const data = await getBusinessSettings();

        setWorkingDays(data.working_days);
        setOpeningTime(data.opening_time.slice(0, 5));
        setClosingTime(data.closing_time.slice(0, 5));
        setDeliveryFeeValue(String(data.delivery_fee));
      } catch (error) {
        console.error('Error al cargar la configuración:', error);
        setError('No se pudo cargar la configuración del negocio.');
      } finally {
        setLoading(false);
      }
    };

    fetchSettings();
  }, []);

  if (loading) {
    return <p>Cargando configuración...</p>;
  }

  if (error) {
    return <p>{error}</p>;
  }

  const handleToggleDay = (day) => {
    setWorkingDays((currentDays) =>
      currentDays.includes(day) ? currentDays.filter((item) => item !== day) : [...currentDays, day],
    );

    setDaysMessage(null);
  };

  const handleSaveDays = async () => {
    try {
      setSavingDays(true);
      setDaysMessage(null);

      const data = await updateWorkingDays(workingDays);

      setWorkingDays(data.working_days);

      setDaysMessage({
        type: 'success',
        text: 'Los días de atención se actualizaron correctamente.',
      });
    } catch (error) {
      console.error('Error al actualizar los días:', error);

      setDaysMessage({
        type: 'error',
        text: error.response?.data?.detail || 'No se pudieron actualizar los días.',
      });
    } finally {
      setSavingDays(false);
    }
  };

  const handleSaveHours = async () => {
    try {
      setSavingHours(true);
      setHoursMessage(null);

      const data = await updateBusinessHours(openingTime, closingTime);

      setOpeningTime(data.opening_time.slice(0, 5));
      setClosingTime(data.closing_time.slice(0, 5));

      setHoursMessage({
        type: 'success',
        text: 'Los horarios se actualizaron correctamente.',
      });
    } catch (error) {
      console.error('Error al actualizar los horarios:', error);

      setHoursMessage({
        type: 'error',
        text: error.response?.data?.detail || 'No se pudieron actualizar los horarios.',
      });
    } finally {
      setSavingHours(false);
    }
  };

  const handleSaveFee = async () => {
    const fee = Number(deliveryFee);

    if (!deliveryFee || !Number.isFinite(fee) || fee <= 0) {
      setFeeMessage({
        type: 'error',
        text: 'Ingresá un costo de envío válido mayor a cero.',
      });
      return;
    }

    try {
      setSavingFee(true);
      setFeeMessage(null);

      const data = await updateDeliveryFee(fee);

      setDeliveryFeeValue(String(data.delivery_fee));

      setFeeMessage({
        type: 'success',
        text: 'El costo de envío se actualizó correctamente.',
      });
    } catch (error) {
      console.error('Error al actualizar el costo de envío:', error);

      setFeeMessage({
        type: 'error',
        text: error.response?.data?.detail || 'No se pudo actualizar el costo de envío.',
      });
    } finally {
      setSavingFee(false);
    }
  };

  return (
    <div>
      <div className="mb-6">
        <h1 className="text-3xl font-bold">Configuración del negocio</h1>
        <p className="text-sm opacity-70 mt-2">Administrá los días, horarios y costos de Antony's.</p>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        {/* Días de atención */}
        <div className="card bg-base-100 border shadow-sm">
          <div className="card-body">
            <h2 className="font-semibold text-lg">Días de atención</h2>

            <p className="text-sm opacity-60">Seleccioná los días en los que el negocio estará disponible.</p>

            <div className="space-y-3 mt-3">
              {weekDays.map((day) => {
                const enabled = workingDays.includes(day.value);

                return (
                  <div key={day.value} className="flex justify-between items-center">
                    <span>{day.label}</span>

                    <input
                      type="checkbox"
                      className="toggle toggle-success"
                      checked={enabled}
                      onChange={() => handleToggleDay(day.value)}
                      disabled={savingDays}
                    />
                  </div>
                );
              })}
            </div>

            {daysMessage && (
              <div className={`alert mt-3 ${daysMessage.type === 'success' ? 'alert-success' : 'alert-error'}`}>
                <span>{daysMessage.text}</span>
              </div>
            )}

            <div className="card-actions justify-end mt-4">
              <button className="btn btn-primary" onClick={handleSaveDays} disabled={savingDays}>
                {savingDays ? 'Guardando...' : 'Guardar días'}
              </button>
            </div>
          </div>
        </div>

        {/* Horarios */}

        {/* Horarios de atención */}
        <div className="card bg-base-100 border shadow-sm">
          <div className="card-body">
            <h2 className="font-semibold text-lg">Horarios de atención</h2>

            <p className="text-sm opacity-60">Configurá el horario de apertura y cierre del negocio.</p>

            <div className="grid grid-cols-2 gap-4 mt-3">
              <div className="form-control">
                <label className="label">
                  <span className="label-text">Apertura</span>
                </label>

                <input
                  type="time"
                  className="input input-bordered w-full"
                  value={openingTime}
                  onChange={(e) => {
                    setOpeningTime(e.target.value);
                    setHoursMessage(null);
                  }}
                  disabled={savingHours}
                />
              </div>

              <div className="form-control">
                <label className="label">
                  <span className="label-text">Cierre</span>
                </label>

                <input
                  type="time"
                  className="input input-bordered w-full"
                  value={closingTime}
                  onChange={(e) => {
                    setClosingTime(e.target.value);
                    setHoursMessage(null);
                  }}
                  disabled={savingHours}
                />
              </div>
            </div>

            {hoursMessage && (
              <div className={`alert mt-3 ${hoursMessage.type === 'success' ? 'alert-success' : 'alert-error'}`}>
                <span>{hoursMessage.text}</span>
              </div>
            )}

            <div className="card-actions justify-end mt-4">
              <button className="btn btn-primary" onClick={handleSaveHours} disabled={savingHours}>
                {savingHours ? 'Guardando...' : 'Guardar horarios'}
              </button>
            </div>
          </div>
        </div>

        {/* Costo de envío */}
        <div className="card bg-base-100 border shadow-sm">
          <div className="card-body">
            <h2 className="font-semibold text-lg">Costo de envío</h2>

            <p className="text-sm opacity-60">
              Configurá el importe que se cobrará por los pedidos con envío a domicilio.
            </p>

            <div className="form-control mt-3">
              <label className="label">
                <span className="label-text">Importe del envío</span>
              </label>

              <label className="input input-bordered flex items-center gap-2">
                <span className="opacity-60">$</span>
                <input
                  type="number"
                  className="grow"
                  min="0.01"
                  step="0.01"
                  value={deliveryFee}
                  onChange={(e) => {
                    setDeliveryFeeValue(e.target.value);
                    setFeeMessage(null);
                  }}
                  placeholder="Ej. 1000"
                  disabled={savingFee}
                />
              </label>
            </div>

            {feeMessage && (
              <div className={`alert mt-3 ${feeMessage.type === 'success' ? 'alert-success' : 'alert-error'}`}>
                <span>{feeMessage.text}</span>
              </div>
            )}

            <div className="card-actions justify-end mt-4">
              <button className="btn btn-primary" onClick={handleSaveFee} disabled={savingFee}>
                {savingFee ? 'Guardando...' : 'Guardar costo'}
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Settings;
