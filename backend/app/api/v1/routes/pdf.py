from fastapi import APIRouter
from fastapi.responses import FileResponse
import os

router = APIRouter()

PDF_PATH = "backend/forms/output.pdf"


@router.get("/download")
def download_pdf():

    if os.path.exists(PDF_PATH):
        return FileResponse(
            PDF_PATH,
            media_type="application/pdf",
            filename="AWAAZ_Filled_Form.pdf"
        )

    return {
        "message": "PDF not found."
    }