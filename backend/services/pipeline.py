import logging
import os
from database import db
from services.stt_service import transcode_audio_to_wav, run_speech_to_text
from services.llm_service import generate_soap_note
from services.billing import track_api_cost

logger = logging.getLogger(__name__)

async def process_audio_chunk(audio_chunk_id: str, file_path: str, session_id: str, user_id: str):
    """
    Orchestrates the entire backend AI pipeline.
    Runs asynchronously as a background task.
    """
    try:
        # 1. Mark chunk as processing
        await db.execute("UPDATE audio_chunks SET status = 'processing' WHERE id = $1", audio_chunk_id)
        
        # 2. Transcode to required Azure WAV format
        wav_path = file_path + ".wav"
        await transcode_audio_to_wav(file_path, wav_path)
        
        # 3. Run Speech-to-Text via Azure
        transcript_text = await run_speech_to_text(wav_path)
        
        # Log STT usage cost (e.g., $0.02 per minute, mock static value here)
        await track_api_cost(user_id, session_id, "azure_speech", 0.02)
        
        if transcript_text:
            # Save transcription
            await db.execute(
                "INSERT INTO transcriptions (session_id, transcript_text) VALUES ($1, $2)",
                session_id, transcript_text
            )
            
            # 4. Concatenate all session transcripts for full context
            records = await db.fetch("SELECT transcript_text FROM transcriptions WHERE session_id = $1 ORDER BY created_at ASC", session_id)
            full_transcript = " ".join([r["transcript_text"] for r in records])
            
            # 5. Generate SOAP Note via Azure OpenAI
            soap_note = await generate_soap_note(full_transcript)
            
            # Log LLM usage cost (mock static value)
            await track_api_cost(user_id, session_id, "azure_openai", 0.01)
            
            # 6. Save generated note (incrementing version)
            existing_note = await db.fetchrow("SELECT version FROM generated_notes WHERE session_id = $1 ORDER BY version DESC LIMIT 1", session_id)
            next_version = (existing_note["version"] + 1) if existing_note else 1
            
            await db.execute(
                "INSERT INTO generated_notes (session_id, note_text, version) VALUES ($1, $2, $3)",
                session_id, soap_note, next_version
            )
        
        # 7. Mark chunk as completed
        await db.execute("UPDATE audio_chunks SET status = 'completed' WHERE id = $1", audio_chunk_id)
        
        # 8. Clean up temporary audio files
        if os.path.exists(file_path):
            os.remove(file_path)
        if os.path.exists(wav_path):
            os.remove(wav_path)
            
    except Exception as e:
        logger.error(f"Pipeline failed for chunk {audio_chunk_id}: {e}")
        await db.execute("UPDATE audio_chunks SET status = 'failed' WHERE id = $1", audio_chunk_id)
        # Note: Frontend handles the 'failed' state and displays a 'Retry' button
