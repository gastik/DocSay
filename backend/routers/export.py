from fastapi import APIRouter, Response, HTTPException
from pydantic import BaseModel

router = APIRouter()

class ExportRequest(BaseModel):
    soap_note: str
    animal_identifier: str
    format: str = "word" # 'word' or 'html'

@router.post("/download")
async def export_note(request: ExportRequest):
    # Standard Veterinary SOAP Structure is already formatted in the string by the LLM
    # We just need to wrap it in a white-labeled HTML document
    
    html_content = f"""
    <html xmlns:o='urn:schemas-microsoft-com:office:office' xmlns:w='urn:schemas-microsoft-com:office:word' xmlns='http://www.w3.org/TR/REC-html40'>
    <head>
        <meta charset="utf-8">
        <title>Clinical Note - {request.animal_identifier}</title>
        <style>
            body {{ font-family: 'Arial', sans-serif; line-height: 1.6; color: #333; }}
            h1 {{ color: #2c3e50; border-bottom: 1px solid #eee; padding-bottom: 10px; }}
            h2 {{ color: #34495e; margin-top: 20px; }}
            .highlight-error {{ color: red; font-weight: bold; background-color: #ffebee; padding: 2px 5px; border-radius: 3px; }}
        </style>
    </head>
    <body>
        <h1>Veterinary Clinical Note</h1>
        <p><strong>Patient Identifier:</strong> {request.animal_identifier}</p>
        <hr/>
        <!-- We use simple replace to convert markdown newlines to BRs if it's plain text, 
             or just inject it if it's already HTML from the frontend -->
        <div style="white-space: pre-wrap;">
            {request.soap_note}
        </div>
    </body>
    </html>
    """

    if request.format == "word":
        headers = {
            'Content-Disposition': f'attachment; filename="clinical_note_{request.animal_identifier}.doc"'
        }
        return Response(content=html_content, media_type="application/msword", headers=headers)
    
    # Default to HTML
    return Response(content=html_content, media_type="text/html")
