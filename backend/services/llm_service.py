import logging
from openai import AsyncAzureOpenAI
from core.config import settings

logger = logging.getLogger(__name__)

async def generate_soap_note(transcription_text: str) -> str:
    """
    Sends the combined transcriptions to Azure OpenAI (gpt-4o-mini) to generate a SOAP note.
    """
    if not settings.AZURE_OPENAI_API_KEY or not settings.AZURE_OPENAI_ENDPOINT:
        logger.warning("No Azure OpenAI credentials found. Returning mock SOAP note.")
        return """
# Subjective
Owner reports dog has been limping since yesterday.
# Objective
Mild swelling on right front paw. HR 120, Temp 101.5.
# Assessment
Soft tissue injury vs foreign body.
# Plan
Rest for 3 days. Prescribe Carprofen <span style='color:red'>[DOSAGE UNKNOWN]</span>. Recheck if not improving.
        """.strip()

    client = AsyncAzureOpenAI(
        azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
        api_key=settings.AZURE_OPENAI_API_KEY,
        api_version="2024-02-15-preview"
    )

    system_prompt = """
    You are a veterinary AI assistant. Your job is to format the provided raw audio transcript into a standard veterinary SOAP note (Subjective, Objective, Assessment, Plan). 
    CRITICAL RULE: If a medication dosage is mentioned but is ambiguous or uncertain, you MUST highlight it using <span style='color:red'>[DOSAGE UNCERTAIN: verify]</span>.
    """

    try:
        response = await client.chat.completions.create(
            model=settings.AZURE_OPENAI_DEPLOYMENT_NAME, # Should be "gpt-4o-mini"
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": transcription_text}
            ],
            temperature=0.2,
            max_tokens=1500
        )
        return response.choices[0].message.content
        
    except Exception as e:
        logger.error(f"LLM Generation failed: {e}")
        # Let the router handle the exception and signal the frontend to show the "Retry" button
        raise
