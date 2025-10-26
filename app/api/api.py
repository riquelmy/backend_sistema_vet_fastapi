from fastapi import APIRouter
from app.api.endpoints import (
    tutores, auth, veterinarios, animais, profile, 
    agendamentos, faq, prontuarios, notificacoes # Adicionado 'notificacoes'
)

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["Autenticação"])
api_router.include_router(profile.router, prefix="/profile", tags=["Perfil"])
api_router.include_router(tutores.router, prefix="/tutores", tags=["Tutores"])
api_router.include_router(veterinarios.router, prefix="/veterinarios", tags=["Veterinários"])
api_router.include_router(animais.router, prefix="/animais", tags=["Animais"])
api_router.include_router(agendamentos.router, prefix="/agendamentos", tags=["Agendamentos"])
api_router.include_router(prontuarios.router, prefix="/prontuarios", tags=["Prontuários e Histórico Clínico"])
api_router.include_router(notificacoes.router, prefix="/notificacoes", tags=["Notificações"]) # Adicionado
api_router.include_router(faq.router, prefix="/faq", tags=["FAQ"])