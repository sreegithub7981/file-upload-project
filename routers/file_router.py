from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
from database.database import SessionLocal
from database.models import File as FileModel
from datetime import datetime
import shutil
import os

router = APIRouter()


@router.get("/")
def home():
    return {"message": "File Upload API is running"}


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    db = SessionLocal()

    file_data = FileModel(
        filename=file.filename,
        filepath=file_path,
        size=file.size,
        uploaded_at=str(datetime.now())
    )

    db.add(file_data)
    db.commit()
    db.refresh(file_data)
    db.close()

    return {
        "message": "File uploaded successfully",
        "id": file_data.id,
        "filename": file_data.filename
    }


@router.get("/files")
def get_files():
    db = SessionLocal()
    files = db.query(FileModel).all()
    db.close()
    return files


@router.get("/download/{filename}")
def download_file(filename: str):
    return FileResponse(f"uploads/{filename}", filename=filename)