from fastapi import APIRouter
from pydantic import BaseModel

from backend.app.services.llm_service import extract_fields
from backend.app.services.pdf_fill_service import fill_pdf

router = APIRouter()


class ExtractionRequest(BaseModel):
    text: str


@router.post("/extract")
def extract(request: ExtractionRequest):

    result = extract_fields(request.text)

    pdf_path = fill_pdf(result["fields"])

    result["pdf"] = pdf_path

    return result