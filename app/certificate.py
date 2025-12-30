from fastapi.responses import FileResponse
from pydantic import BaseModel
import uuid
from PIL import Image, ImageDraw, ImageFont



class CertificateRequest(BaseModel):
    """Model for certificate request data."""
    name: str


async def generate_certificate(data: CertificateRequest):

    # 1. Load your certificate template
    template = Image.open("certificate_template.png")

    draw = ImageDraw.Draw(template)

    # 2. Define the font & placement
    font = ImageFont.truetype("fonts/YourFont.ttf", 80)  # adjust size
    NAME_POSITION = (1100, 900)  # <-- adjust this to match your template

    # 3. Draw the name on the certificate
    draw.text(NAME_POSITION, data.name, fill=(0, 0, 0), font=font, anchor="mm")

    # 4. Save as temporary PNG
    unique_id = uuid.uuid4().hex
    image_path = f"/tmp/{unique_id}.png"
    template.save(image_path)

    # 5. Convert PNG to PDF (optional)
    pdf_path = f"/tmp/{unique_id}.pdf"
    template.convert("RGB").save(pdf_path, "PDF")

    return FileResponse(
        pdf_path,
        media_type="application/pdf",
        filename=f"PostmanMaze_Certificate_{data.name.replace(' ', '_')}.pdf"
    )