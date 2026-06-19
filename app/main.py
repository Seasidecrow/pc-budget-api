from fastapi import FastAPI

from app.models import DiagnosisRequest, DiagnosisResponse
from app.recommend import diagnose

app = FastAPI(title="PC Budget Diagnosis API")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/recommend", response_model=DiagnosisResponse)
def recommend(request: DiagnosisRequest) -> DiagnosisResponse:
    return diagnose(request.budget, request.game, request.resolution)
