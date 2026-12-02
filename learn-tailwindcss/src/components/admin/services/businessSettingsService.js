import axios from 'axios';

const API_URL = import.meta.env.VITE_API_URL;

// Obtener configuración actual del negocio
export const getBusinessSettings = async () => {
  const response = await axios.get(`${API_URL}/business-settings/`);

  return response.data;
};

// Actualizar días de atención
export const updateWorkingDays = async (workingDays) => {
  const response = await axios.put(`${API_URL}/business-settings/working-days`, {
    working_days: workingDays,
  });

  return response.data;
};

// Actualizar horarios de atención
export const updateBusinessHours = async (openingTime, closingTime) => {
  const response = await axios.put(`${API_URL}/business-settings/business-hours`, {
    opening_time: openingTime,
    closing_time: closingTime,
  });

  return response.data;
};

// Actualizar costo de envío
export const updateDeliveryFee = async (deliveryFee) => {
  const response = await axios.put(`${API_URL}/business-settings/delivery-fee`, {
    delivery_fee: deliveryFee,
  });

  return response.data;
};
