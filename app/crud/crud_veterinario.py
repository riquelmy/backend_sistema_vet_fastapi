from sqlalchemy.orm import Session
from app.models.veterinario import Veterinario
from app.schemas.veterinario import VeterinarioCreate
from app.core.security import get_password_hash
from . import crud_telefone

def get_veterinario_by_email(db: Session, email: str):
    return db.query(Veterinario).filter(Veterinario.email == email).first()

def create_veterinario(db: Session, veterinario: VeterinarioCreate):
    telefones_data = veterinario.telefones
    vet_data = veterinario.model_dump(exclude={"telefones", "senha"})

    hashed_password = get_password_hash(veterinario.senha)
    db_veterinario = Veterinario(**vet_data, senha_hash=hashed_password)

    db.add(db_veterinario)
    db.commit()
    db.refresh(db_veterinario)

    if telefones_data:
        crud_telefone.create_telefones_for_veterinario(db=db, telefones=telefones_data, vet_id=db_veterinario.id_veterinario)
        db.refresh(db_veterinario)

    return db_veterinario