from backend.app.services.speech_service import transcribe_audio
from fastapi import APIRouter, UploadFile, File
import os
import shutil

router = APIRouter(prefix="/audio", tags=["Audio"])

UPLOAD_FOLDER = "backend/uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload")
async def upload_audio(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = transcribe_audio(file_path)

    return {
        "message": "Audio uploaded successfully",
        "filename": file.filename,
        "transcription": result["text"],
        "language": result["language"]
    }