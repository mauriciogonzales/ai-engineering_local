from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.services.llm_service import generate_estimation

router = APIRouter(tags=["Estimations"])

class EstimationRequest(BaseModel):
    transcription: str = Field(
        ...,
        min_length=10,
        description="Texto de la transcripción de la reunión con el cliente",
    )


class EstimationResponse(BaseModel):
    estimation: str
    model: str
    provider: str
    tokens_used: int | None = None


@router.get("/test")
def test_endpoint():
    return {"status": "ok", "message": "Router de estimaciones activo"}


@router.post("/estimate", response_model=EstimationResponse)
def create_estimation(request: EstimationRequest):
    try:
        result = generate_estimation(request.transcription)
        return EstimationResponse(**result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al generar la estimación: {str(e)}")





