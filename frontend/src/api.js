import axios from "axios";
const API_BASE = process.env.REACT_APP_API_BASE || "http://127.0.0.1:8000/api";

export async function uploadFile(file) {
  const form = new FormData();
  form.append("file", file);
  const resp = await axios.post(`${API_BASE}/upload`, form, {
    headers: { "Content-Type": "multipart/form-data" }
  });
  return resp.data;
}
