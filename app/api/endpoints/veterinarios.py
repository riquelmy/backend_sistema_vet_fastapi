from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.crud import crud_tutor, crud_veterinario
from app.schemas import veterinario as vet_schema
from app.db.session import get_db

router = APIRouter()

@router.post("/", response_model=vet_schema.VeterinarioResponse, status_code=201)
def create_veterinario_endpoint(veterinario: vet_schema.VeterinarioCreate, db: Session = Depends(get_db)):
    db_vet = crud_veterinario.get_veterinario_by_email(db, email=veterinario.email)
    if db_vet:
        raise HTTPException(status_code=400, detail="Email já cadastrado.")

    db_tutor = crud_tutor.get_tutor_by_email(db, email=veterinario.email)
    if db_tutor:
        raise HTTPException(status_code=400, detail="Email já cadastrado.")

    return crud_veterinario.create_veterinario(db=db, veterinario=veterinario)