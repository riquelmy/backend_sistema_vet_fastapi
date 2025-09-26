from sqlalchemy.orm import Session
from app.models.tutor import Tutor
from app.schemas.tutor import TutorCreate
from app.core.security import get_password_hash

def get_tutor_by_email(db: Session, email: str):
    return db.query(Tutor).filter(Tutor.email == email).first()

def create_tutor(db: Session, tutor: TutorCreate):
    hashed_password = get_password_hash(tutor.senha)
    db_tutor = Tutor(
        nome=tutor.nome,
        email=tutor.email,
        cpf=tutor.cpf,
        senha_hash=hashed_password
    )
    db.add(db_tutor)
    db.commit()
    db.refresh(db_tutor)
    return db_tutor