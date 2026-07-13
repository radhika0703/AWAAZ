from fastapi import APIRouter
from pydantic import BaseModel

from backend.app.services.llm_service import extract_fields

router = APIRouter()


class ExtractionRequest(BaseModel):
    text: str


@router.post("/extract")
def extract(request: ExtractionRequest):
    result = extract_fields(request.text)
    return result