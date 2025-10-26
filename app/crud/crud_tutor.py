
from sqlalchemy.orm import Session
from app.models.tutor import Tutor
from app.schemas.tutor import TutorCreate
from app.core.security import get_password_hash
from . import crud_telefone

def get_tutor_by_email(db: Session, email: str):
    return db.query(Tutor).filter(Tutor.email == email).first()

def create_tutor(db: Session, tutor: TutorCreate):
    telefones_data = tutor.telefones
    tutor_data = tutor.model_dump(exclude={"telefones", "senha"})
    
    hashed_password = get_password_hash(tutor.senha)
    db_tutor = Tutor(**tutor_data, senha_hash=hashed_password)
    
    db.add(db_tutor)
    db.commit()
    db.refresh(db_tutor)
    
    if telefones_data:
        crud_telefone.create_telefones_for_tutor(db=db, telefones=telefones_data, tutor_id=db_tutor.id_tutor)
        db.refresh(db_tutor)
    
    return db_tutor