import axios from 'axios';

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000/api',
  timeout: 45000,
});

export const fetchComplaints = () => api.get('/complaints').then((r) => r.data);
export const createComplaint = (complaint) =>
  api.post('/complaints', { complaint }).then((r) => r.data);
export const errorText = (err) =>
  err.response?.data?.error || 'Cannot reach the server. Check that Flask is running.';
