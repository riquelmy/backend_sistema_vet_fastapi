from sqlalchemy.orm import Session
from app.models.vacina_aplicada import VacinaAplicada
from app.schemas.vacina_aplicada import VacinaAplicadaCreate

def create_vacina(db: Session, vacina: VacinaAplicadaCreate, prontuario_id: int) -> VacinaAplicada:
    db_vacina = VacinaAplicada(**vacina.model_dump(), id_prontuario=prontuario_id)
    db.add(db_vacina)
    db.commit()
    db.refresh(db_vacina)
    return db_vacina