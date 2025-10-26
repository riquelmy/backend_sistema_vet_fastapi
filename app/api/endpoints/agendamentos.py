from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.schemas.agendamento import AgendamentoCreate, AgendamentoResponse
from app.crud import crud_agendamento, crud_animal
from app.api.deps import get_current_tutor, get_current_user
from app.models.tutor import Tutor

router = APIRouter()

@router.post("/", response_model=AgendamentoResponse, status_code=status.HTTP_201_CREATED)
def create_agendamento(
    agendamento: AgendamentoCreate,
    db: Session = Depends(get_db),
    current_tutor: Tutor = Depends(get_current_tutor)
):
    """
    Tutor cria um novo agendamento para um de seus animais.
    """
    animal = crud_animal.get_animal(db, animal_id=agendamento.id_animal)
    if not animal or animal.id_tutor != current_tutor.id_tutor:
        raise HTTPException(status_code=404, detail="Animal não encontrado ou não pertence a este tutor.")
    
    return crud_agendamento.create_agendamento(db=db, agendamento=agendamento, tutor_id=current_tutor.id_tutor)


@router.get("/meus", response_model=List[AgendamentoResponse])
def read_meus_agendamentos(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    """
    Lista agendamentos. Tutores veem os seus, Veterinários veem os deles.
    """
    if current_user.role == "tutor":
        return crud_agendamento.get_agendamentos_by_tutor(db, tutor_id=current_user.id_tutor)
    elif current_user.role == "veterinario":
        return crud_agendamento.get_agendamentos_by_veterinario(db, vet_id=current_user.id_veterinario)
    return []