from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.schemas.notificacao import NotificacaoResponse
from app.crud import crud_notificacao
from app.api.deps import get_current_tutor
from app.models.tutor import Tutor

router = APIRouter()

@router.get("/me", response_model=List[NotificacaoResponse])
def read_my_notificacoes(
    db: Session = Depends(get_db),
    current_tutor: Tutor = Depends(get_current_tutor),
    skip: int = 0,
    limit: int = 100
):
    """
    (Tutor) Retorna todas as notificações e lembretes para o tutor autenticado.
    """
    notificacoes = crud_notificacao.get_notificacoes_by_tutor(
        db, tutor_id=current_tutor.id_tutor, skip=skip, limit=limit
    )
    return notificacoes