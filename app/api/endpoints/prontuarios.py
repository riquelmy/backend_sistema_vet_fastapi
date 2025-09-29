from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.schemas.prontuario import ProntuarioCreate, ProntuarioResponse
from app.schemas.exame import ExameCreate, ExameResponse
from app.schemas.vacina_aplicada import VacinaAplicadaCreate, VacinaAplicadaResponse
from app.crud import crud_prontuario, crud_animal, crud_exame, crud_vacina
from app.api.deps import get_current_tutor, get_current_veterinario
from app.models.tutor import Tutor
from app.models.veterinario import Veterinario

router = APIRouter()

@router.post("/", response_model=ProntuarioResponse, status_code=status.HTTP_201_CREATED)
def create_prontuario(
    prontuario: ProntuarioCreate,
    db: Session = Depends(get_db),
    current_vet: Veterinario = Depends(get_current_veterinario)
):
    """
    (Veterinário) Cria um novo prontuário para um agendamento.
    """
    return crud_prontuario.create_prontuario(db=db, prontuario=prontuario)

@router.get("/animal/{animal_id}", response_model=List[ProntuarioResponse])
def read_prontuarios_for_animal(
    animal_id: int,
    db: Session = Depends(get_db),
    current_tutor: Tutor = Depends(get_current_tutor)
):
    """
    (Tutor) Lista todos os prontuários (histórico clínico) de um animal específico.
    """
    animal = crud_animal.get_animal(db, animal_id=animal_id)
    if not animal or animal.id_tutor != current_tutor.id_tutor:
        raise HTTPException(status_code=404, detail="Animal não encontrado ou não pertence ao tutor.")
    
    return crud_prontuario.get_prontuarios_by_animal(db=db, animal_id=animal_id)

@router.post("/{prontuario_id}/exames", response_model=ExameResponse, status_code=status.HTTP_201_CREATED)
def create_exame_for_prontuario(
    prontuario_id: int,
    exame: ExameCreate,
    db: Session = Depends(get_db),
    current_vet: Veterinario = Depends(get_current_veterinario)
):
    """
    (Veterinário) Adiciona um novo exame a um prontuário existente.
    """
    db_prontuario = crud_prontuario.get_prontuario(db, prontuario_id=prontuario_id)
    if not db_prontuario:
        raise HTTPException(status_code=404, detail="Prontuário não encontrado.")
    return crud_exame.create_exame(db=db, exame=exame, prontuario_id=prontuario_id)

@router.post("/{prontuario_id}/vacinas", response_model=VacinaAplicadaResponse, status_code=status.HTTP_201_CREATED)
def create_vacina_for_prontuario(
    prontuario_id: int,
    vacina: VacinaAplicadaCreate,
    db: Session = Depends(get_db),
    current_vet: Veterinario = Depends(get_current_veterinario)
):
    """
    (Veterinário) Adiciona uma nova vacina a um prontuário existente.
    """
    db_prontuario = crud_prontuario.get_prontuario(db, prontuario_id=prontuario_id)
    if not db_prontuario:
        raise HTTPException(status_code=404, detail="Prontuário não encontrado.")
    return crud_vacina.create_vacina(db=db, vacina=vacina, prontuario_id=prontuario_id)