from sqlalchemy.orm import Session
from app.models.agendamento import Agendamento 
from app.schemas.agendamento import AgendamentoCreate
from app.crud import crud_notificacao 

def create_agendamento(db: Session, agendamento: AgendamentoCreate, tutor_id: int):
    db_agendamento = Agendamento(**agendamento.model_dump())
    db.add(db_agendamento)
    db.commit()
    db.refresh(db_agendamento)

    mensagem = f"Lembrete: Agendamento de {agendamento.tipo_servico} para {agendamento.data_hora.strftime('%d/%m/%Y às %H:%M')}."
    crud_notificacao.create_notificacao(db, 
        mensagem=mensagem, 
        tutor_id=tutor_id, 
        agendamento_id=db_agendamento.id_agendamento
    )

    return db_agendamento

def get_agendamentos_by_tutor(db: Session, tutor_id: int):
    from app.models.animal import Animal
    return db.query(Agendamento).join(Animal).filter(Animal.id_tutor == tutor_id).all()

def get_agendamentos_by_veterinario(db: Session, vet_id: int):
    return db.query(Agendamento).filter(Agendamento.id_veterinario == vet_id).all()