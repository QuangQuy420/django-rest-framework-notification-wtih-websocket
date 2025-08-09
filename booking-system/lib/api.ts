// lib/api.js
import axios from "axios";

const API_BASE = "http://localhost:8000/api"; // Django API base

export const api = axios.create({
  baseURL: API_BASE,
});

// Add token to each request
api.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");
  if (token) config.headers.Authorization = `Token ${token}`;
  return config;
});
