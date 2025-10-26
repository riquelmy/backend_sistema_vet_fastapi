from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks 
from sqlalchemy.orm import Session
from app.crud import crud_tutor, crud_veterinario
from app.schemas import tutor as tutor_schema
from app.db.session import get_db
from app.core.email import send_welcome_email 

router = APIRouter()

@router.post("/", response_model=tutor_schema.TutorResponse, status_code=201)
def create_tutor_endpoint(
    tutor: tutor_schema.TutorCreate,
    background_tasks: BackgroundTasks, 
    db: Session = Depends(get_db)
):
    db_tutor = crud_tutor.get_tutor_by_email(db, email=tutor.email)
    if db_tutor:
        raise HTTPException(status_code=400, detail="Email já cadastrado.")

    db_vet = crud_veterinario.get_veterinario_by_email(db, email=tutor.email)
    if db_vet:
        raise HTTPException(status_code=400, detail="Email já cadastrado.")

    new_tutor = crud_tutor.create_tutor(db=db, tutor=tutor)

    background_tasks.add_task(
        send_welcome_email,
        email_to=new_tutor.email,
        username=new_tutor.nome
    )
    
    return new_tutor