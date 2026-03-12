// src/api/signals.js

const BASE_URL = "http://localhost:8004";

// Centralized fetch wrapper
const request = async (endpoint, options = {}) => {
  try {
    const response = await fetch(`${BASE_URL}${endpoint}`, {
      headers: {
        "Content-Type": "application/json",
      },
      ...options,
    });

    if (!response.ok) {
      const errorText = await response.text();
      throw new Error(`Error ${response.status}: ${errorText}`);
    }

    return await response.json();
  } catch (error) {
    console.error("Signals API Error:", error.message);
    return [];
  }
};

// GET all signals
export const getSignals = async () => {
  return await request("/signals");
};

// Optional: GET single signal by ID
export const getSignalById = async (id) => {
  return await request(`/signals/${id}`);
};

// Optional: POST new signal
export const createSignal = async (signalData) => {
  return await request("/signals", {
    method: "POST",
    body: JSON.stringify(signalData),
  });
};