import axios from "axios";

const AUTH_API = axios.create({
  baseURL: "http://127.0.0.1:8000",
  headers: {
    "Content-Type": "application/json",
  },
});

// Attach token automatically
AUTH_API.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const loginUser = (data) =>
  AUTH_API.post("/auth/login", data);

export const registerUser = (data) =>
  AUTH_API.post("/auth/register", data);