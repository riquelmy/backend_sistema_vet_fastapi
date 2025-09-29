from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.schemas.animal import AnimalCreate, AnimalResponse
from app.crud import crud_animal
from app.api.deps import get_current_tutor
from app.models.tutor import Tutor

router = APIRouter()

@router.post("/", response_model=AnimalResponse, status_code=status.HTTP_201_CREATED)
def create_animal_for_tutor(
    animal: AnimalCreate, 
    db: Session = Depends(get_db), 
    current_tutor: Tutor = Depends(get_current_tutor)
):
    """
    Cria um novo animal para o tutor autenticado.
    """
    return crud_animal.create_animal(db=db, animal=animal, tutor_id=current_tutor.id_tutor)

@router.get("/", response_model=List[AnimalResponse])
def read_animais_from_tutor(
    db: Session = Depends(get_db),
    current_tutor: Tutor = Depends(get_current_tutor),
    skip: int = 0,
    limit: int = 100
):
    """
    Lista todos os animais do tutor autenticado.
    """
    animais = crud_animal.get_animais_by_tutor(db, tutor_id=current_tutor.id_tutor, skip=skip, limit=limit)
    return animais