import axios from "axios";

const api = axios.create({ baseURL: "https://adevrtisemet-weside-3.onrender.com/api" });

// Add the token to every request
api.interceptors.request.use((config) => {
  const token = sessionStorage.getItem("token"); // cleared when the tab closes
  if (token) config.headers.Authorization = `Token ${token}`;
  return config;
});

// Expired or invalid token: clear it and go to login
api.interceptors.response.use(null, (error) => {
  if (error.response?.status === 401) {
    sessionStorage.removeItem("token");
    window.location.assign("/login");
  }
  return Promise.reject(error);
});

// Turn any API error into readable text
export function errorText(error) {
  const data = error.response?.data;
  if (!data) return "Cannot reach the server. Is Django running?";
  if (typeof data !== "object") return "Server error. Check the Django terminal.";
  return Object.entries(data).map(([k, v]) => `${k}: ${[v].flat().join(" ")}`).join(" | ");
}
export default api;
