from fastapi import APIRouter
from app.api.endpoints import tutores, auth, veterinarios

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["Autenticação"])
api_router.include_router(tutores.router, prefix="/tutores", tags=["Tutores"])
api_router.include_router(veterinarios.router, prefix="/veterinarios", tags=["Veterinários"])