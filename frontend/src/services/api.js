import axios from "axios";

const api = axios.create({
  baseURL: "http://localhost:8000/api",
});

export const fetchNews = () => api.get("/news").then((res) => res.data);
