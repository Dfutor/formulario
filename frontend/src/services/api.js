import axios from "axios";

const api = axios.create({
  baseURL: "http://localhost:5000/api",
});

// Añadimos el token automáticamente si existe
api.interceptors.request.use((config) => {
  const token = localStorage.getItem("authToken");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export default {
  register(data) {
    return api.post("/auth/register", data);
  },
  login(data) {
    return api.post("/auth/login", data);
  },
  getPasswords() {
    return api.get("/passwords");
  },
  createPassword(data) {
    return api.post("/passwords", data);
  },
  updatePassword(id, data) {
    return api.put(`/passwords/${id}`, data);
  },
  deletePassword(id) {
    return api.delete(`/passwords/${id}`);
  },
};
