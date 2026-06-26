import os
import asyncio
import azure.cognitiveservices.speech as speechsdk
from core.config import settings
import logging

logger = logging.getLogger(__name__)

async def transcode_audio_to_wav(input_file_path: str, output_file_path: str):
    """
    MVP Transcoding mock function.
    In production, this would use ffmpeg (via a python wrapper or subprocess) 
    to convert webm/mp4 from the browser into a standard 16kHz WAV format required by Azure STT.
    """
    logger.info(f"Transcoding {input_file_path} to {output_file_path}")
    # Mocking transcode by just copying for now
    import shutil
    shutil.copyfile(input_file_path, output_file_path)
    return output_file_path

async def run_speech_to_text(audio_file_path: str) -> str:
    """
    Sends the WAV file to Azure Speech Services for transcription.
    """
    # This is the actual Azure SDK integration pattern
    # For MVP without keys, we wrap in a try-catch to mock if keys are empty
    
    if not os.getenv("SPEECH_KEY") or not os.getenv("SPEECH_REGION"):
        logger.warning("No Azure Speech credentials found. Returning mock transcription.")
        return "This is a mock transcription of the veterinary session, focusing on a dog with a slight limp."

    speech_config = speechsdk.SpeechConfig(
        subscription=os.environ.get('SPEECH_KEY'), 
        region=os.environ.get('SPEECH_REGION')
    )
    audio_config = speechsdk.audio.AudioConfig(filename=audio_file_path)
    
    speech_recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)
    
    # Perform transcription (run blocking call in executor to prevent freezing the FastAPI event loop)
    loop = asyncio.get_event_loop()
    result = await loop.run_in_executor(None, speech_recognizer.recognize_once_async().get)
    
    if result.reason == speechsdk.ResultReason.RecognizedSpeech:
        return result.text
    elif result.reason == speechsdk.ResultReason.NoMatch:
        return ""
    elif result.reason == speechsdk.ResultReason.Canceled:
        cancellation_details = result.cancellation_details
        raise Exception(f"Speech Recognition canceled: {cancellation_details.reason}")
