/**
 * Centralized Axios instance.
 * All components import from here — never construct axios calls with raw URLs.
 * To switch the backend (e.g. new ngrok URL) update VITE_API_URL in .env only.
 */
import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_URL ?? '/api'

const apiClient = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
    'ngrok-skip-browser-warning': '1',
  },
})

export default apiClient
export { API_BASE }
