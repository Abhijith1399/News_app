import axios from "axios";

// Create axios instance for Events microservice
const EVENTS_API = axios.create({
  baseURL: "http://localhost:8002",
});

// Automatically attach token to every request
EVENTS_API.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");

  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }

  return config;
});

// 🔹 Get all events
export const fetchEvents = () => {
  return EVENTS_API.get("/events");
};

// 🔹 Get single event by ID
export const fetchEventById = (id) => {
  return EVENTS_API.get(`/events/${id}`);
};

// 🔹 Create event
export const createEvent = (data) => {
  return EVENTS_API.post("/events", data);
};

// 🔹 Update event
export const updateEvent = (id, data) => {
  return EVENTS_API.put(`/events/${id}`, data);
};

// 🔹 Delete event
export const deleteEvent = (id) => {
  return EVENTS_API.delete(`/events/${id}`);
};