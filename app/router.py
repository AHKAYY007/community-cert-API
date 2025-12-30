from fastapi import APIRouter
from app.certificate import (
    generate_certificate, 
    CertificateRequest
)

router = APIRouter(
    prefix="/certificate",
    tags=["certificate"],
)


@router.post("/generate")
async def create_cert(data: CertificateRequest):
    """Endpoint to generate a certificate based on user data."""

    certificate = await generate_certificate(data)
    return certificate