from fastapi import APIRouter

from app.schemas.request import PredictionRequest
from app.schemas.response import PredictionResponse
from app.services.predictor import RelevantPriorPredictor

router = APIRouter()
predictor = RelevantPriorPredictor()


@router.get("/health")
def health_check() -> dict:
    return {"status": "ok"}


@router.post("/predict", response_model=PredictionResponse)
def predict(payload: PredictionRequest) -> PredictionResponse:
    return predictor.predict(payload)