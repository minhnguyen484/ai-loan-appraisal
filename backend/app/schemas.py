from pydantic import BaseModel
from typing import Optional, Dict, Any

class PredictRequest(BaseModel):
    application_id: Optional[str]

class PredictResponse(BaseModel):
    application_id: str
    score: float
    decision: str
    reasons: Dict[str, float]  # simple explainability
    fraud_flag: bool
    raw: Optional[Dict[str, Any]] = None
