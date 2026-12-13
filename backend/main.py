import os
from pathlib import Path
from typing import Optional
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv

from backend.ai_engine import analyze_emergency
from backend.database import init_db, save_report

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

app = FastAPI(title="ResQAI API", version="1.0.0")
init_db()

app.mount("/static", StaticFiles(directory=BASE_DIR / "frontend"), name="static")

@app.get("/")
def home():
    return FileResponse(BASE_DIR / "frontend" / "index.html")

@app.get("/style.css")
def styles():
    return FileResponse(BASE_DIR / "frontend" / "style.css", media_type="text/css")

@app.get("/script.js")
def scripts():
    return FileResponse(BASE_DIR / "frontend" / "script.js", media_type="application/javascript")

@app.get("/api/health")
def health():
    return {"status": "ok", "gemini_configured": bool(os.getenv("GEMINI_API_KEY"))}

@app.post("/api/analyze")
async def analyze(
    description: str = Form(""),
    location: str = Form(""),
    language: str = Form("English"),
    file: Optional[UploadFile] = File(None)
):
    if not description.strip() and file is None:
        raise HTTPException(status_code=400, detail="Provide a description or attach a file.")

    file_bytes, mime_type = None, None
    if file:
        allowed = {"image/jpeg", "image/png", "image/webp", "audio/mpeg", "audio/mp3", "audio/wav", "audio/x-wav", "audio/mp4", "audio/m4a", "audio/ogg"}
        mime_type = file.content_type or "application/octet-stream"
        if mime_type not in allowed:
            raise HTTPException(status_code=400, detail="Unsupported file type. Upload an image or audio file.")
        file_bytes = await file.read()
        if len(file_bytes) > 10 * 1024 * 1024:
            raise HTTPException(status_code=400, detail="File exceeds 10 MB limit.")

    try:
        result = analyze_emergency(
            description=description.strip(),
            location=location.strip(),
            language=language,
            file_bytes=file_bytes,
            mime_type=mime_type
        )
        save_report(result, description, location)
        return result
    except Exception as exc:
        message = str(exc)
        if "GEMINI_API_KEY" in message:
            raise HTTPException(status_code=503, detail=message)
        raise HTTPException(status_code=502, detail=f"AI analysis error: {message[:350]}")
