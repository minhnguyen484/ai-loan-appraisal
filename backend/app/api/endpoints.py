from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from fastapi.responses import FileResponse
from ..services.feature_parser import parse_loan_features_from_text
import os, shutil, uuid
from ..config import settings
from ..services.model_serving import ModelService
from ..services.ocr_service import ocr_extract_text
from ..schemas import PredictResponse

router = APIRouter()
model_service = ModelService()

# ensure upload dir
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

@router.post("/upload", response_model=PredictResponse)
async def upload_and_predict(file: UploadFile = File(...)):
    # Save file
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in [".png",".jpg",".jpeg",".pdf",".tiff"]:
        raise HTTPException(status_code=400, detail="Unsupported file type.")
    uid = str(uuid.uuid4())
    save_path = os.path.join(settings.UPLOAD_DIR, f"{uid}{ext}")
    with open(save_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # OCR (demo)
    extracted = ocr_extract_text(save_path)

    # Parse features from OCR text
    sample = parse_loan_features_from_text(extracted)

    # Convert to DataFrame for model prediction
    import pandas as pd
    X = pd.DataFrame([sample])

    probs = model_service.predict(X)
    score = float(probs[0])
    decision = "Decline" if score > 0.5 else "Approve"
    reasons = {"credit_score": 0.3, "dti": 0.2}  # stub: add SHAP values later

    safe_ocr = extracted[:1000] if extracted else ""
    safe_ocr = safe_ocr.encode("utf-8", "ignore").decode("utf-8", "ignore")

    return PredictResponse(
        application_id=uid,
        score=score,
        decision=decision,
        reasons=reasons,
        fraud_flag=False,
        raw={"ocr": safe_ocr}
    )

@router.get("/uploads/{filename}")
async def get_upload(filename: str):
    path = os.path.join(settings.UPLOAD_DIR, filename)
    if not os.path.exists(path):
        raise HTTPException(404, "File not found")
    return FileResponse(path)
