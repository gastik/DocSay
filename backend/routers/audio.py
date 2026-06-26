from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException, BackgroundTasks
from core.dependencies import get_current_user_id
from database import db
from services.pipeline import process_audio_chunk
import shutil
import uuid
import os

router = APIRouter()

# Ensure local temp directory exists
TEMP_DIR = "temp_audio"
os.makedirs(TEMP_DIR, exist_ok=True)

@router.post("/upload")
async def upload_audio(
    background_tasks: BackgroundTasks,
    session_id: str = Form(...),
    file: UploadFile = File(...),
    user_id: str = Depends(get_current_user_id)
):
    # Verify session belongs to user
    session = await db.fetchrow("SELECT id FROM sessions WHERE id = $1 AND user_id = $2", session_id, user_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found or unauthorized")
        
    file_extension = file.filename.split('.')[-1] if '.' in file.filename else 'raw'
    file_path = f"{TEMP_DIR}/{uuid.uuid4()}.{file_extension}"
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Write to DB so we know to which session the chunk belongs
    chunk_id = await db.fetchval(
        "INSERT INTO audio_chunks (session_id, file_path, status) VALUES ($1, $2, 'pending') RETURNING id",
        session_id, file_path
    )
    
    # Trigger the background pipeline orchestration
    background_tasks.add_task(process_audio_chunk, str(chunk_id), file_path, session_id, user_id)
    
    return {"message": "Audio saved successfully", "file_path": file_path, "status": "processing"}
