import React, { useState } from "react";
import { uploadFile } from "../api";

export default function UploadForm() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  async function onSubmit(e) {
    e.preventDefault();
    if(!file) return alert("Chọn file trước");
    setLoading(true);
    try {
      const res = await uploadFile(file);
      setResult(res);
    } catch (err) {
      alert("Error: " + (err.response?.data?.detail || err.message));
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={{maxWidth:800, margin:"auto"}}>
      <h2>Upload hồ sơ (ảnh/PDF)</h2>
      <form onSubmit={onSubmit}>
        <input type="file" accept=".png,.jpg,.jpeg,.pdf" onChange={e=>setFile(e.target.files[0])} />
        <br/><br/>
        <button type="submit" disabled={loading}>{loading ? "Đang xử lý..." : "Upload & Predict"}</button>
      </form>

      {result && (
        <div style={{marginTop:20}}>
          <h3>Kết quả</h3>
          <p><strong>Application ID:</strong> {result.application_id}</p>
          <p><strong>Score:</strong> {result.score}</p>
          <p><strong>Decision:</strong> {result.decision}</p>
          <p><strong>Fraud:</strong> {result.fraud_flag ? "Yes" : "No"}</p>
          <p><strong>OCR snippet:</strong> {result.raw?.ocr}</p>
        </div>
      )}
    </div>
  );
}
