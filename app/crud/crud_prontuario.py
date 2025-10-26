from sqlalchemy.orm import Session
from app.models.prontuario import Prontuario
from app.models.agendamento import Agendamento, StatusAgendamentoEnum
from app.models.animal import Animal
from app.schemas.prontuario import ProntuarioCreate

def create_prontuario(db: Session, prontuario: ProntuarioCreate) -> Prontuario:
    db_prontuario = Prontuario(
        id_agendamento=prontuario.id_agendamento,
        observacoes_clinicas=prontuario.observacoes_clinicas,
        diagnostico=prontuario.diagnostico,
        tratamento_prescrito=prontuario.tratamento_prescrito
    )
    db.add(db_prontuario)
    
    db_agendamento = db.query(Agendamento).filter(Agendamento.id_agendamento == prontuario.id_agendamento).first()
    if db_agendamento:
        db_agendamento.status = StatusAgendamentoEnum.realizado
        
    db.commit()
    db.refresh(db_prontuario)
    return db_prontuario

def get_prontuarios_by_animal(db: Session, animal_id: int) -> list[Prontuario]:
    return db.query(Prontuario)\
             .join(Prontuario.agendamento)\
             .filter(Agendamento.id_animal == animal_id)\
             .all()

def get_prontuario(db: Session, prontuario_id: int) -> Prontuario | None:
    return db.query(Prontuario).filter(Prontuario.id_prontuario == prontuario_id).first()