from sqlalchemy.orm import Session
from app.models.notificacao import Notificacao

def create_notificacao(db: Session, *, mensagem: str, tutor_id: int, agendamento_id: int | None = None) -> Notificacao:
    """
    Cria uma nova notificação no banco de dados.
    """
    db_notificacao = Notificacao(
        mensagem=mensagem,
        id_tutor=tutor_id,
        id_agendamento=agendamento_id
    )
    db.add(db_notificacao)
    db.commit()
    db.refresh(db_notificacao)
    return db_notificacao

def get_notificacoes_by_tutor(db: Session, tutor_id: int, skip: int = 0, limit: int = 100) -> list[Notificacao]:
    """
    Busca todas as notificações de um tutor específico.
    """
    return db.query(Notificacao).filter(Notificacao.id_tutor == tutor_id).order_by(Notificacao.data_envio.desc()).offset(skip).limit(limit).all()