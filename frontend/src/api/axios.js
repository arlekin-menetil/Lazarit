import axios from "axios"

const api = axios.create({
  baseURL: "http://localhost:8000/api",  // твой backend
  withCredentials: true,                 // если JWT/cookies
})

export default api
