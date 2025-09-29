from sqlalchemy.orm import Session
from app.models.exame import Exame
from app.schemas.exame import ExameCreate

def create_exame(db: Session, exame: ExameCreate, prontuario_id: int) -> Exame:
    db_exame = Exame(**exame.model_dump(), id_prontuario=prontuario_id)
    db.add(db_exame)
    db.commit()
    db.refresh(db_exame)
    return db_exame