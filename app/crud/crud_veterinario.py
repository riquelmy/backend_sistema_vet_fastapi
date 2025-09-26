from sqlalchemy.orm import Session
from app.models.veterinario import Veterinario
from app.schemas.veterinario import VeterinarioCreate
from app.core.security import get_password_hash

def get_veterinario_by_email(db: Session, email: str):
    return db.query(Veterinario).filter(Veterinario.email == email).first()

def create_veterinario(db: Session, veterinario: VeterinarioCreate):
    hashed_password = get_password_hash(veterinario.senha)
    db_veterinario = Veterinario(
        nome=veterinario.nome,
        email=veterinario.email,
        crmv=veterinario.crmv,
        especialidade=veterinario.especialidade,
        senha_hash=hashed_password
    )
    db.add(db_veterinario)
    db.commit()
    db.refresh(db_veterinario)
    return db_veterinario