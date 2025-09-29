from sqlalchemy import Column, Integer, Text, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base

class Notificacao(Base):
    __tablename__ = "notificacao"

    id_notificacao = Column(Integer, primary_key=True, index=True)
    id_tutor = Column(Integer, ForeignKey("tutor.id_tutor", ondelete="CASCADE"), nullable=False)
    id_agendamento = Column(Integer, ForeignKey("agendamento.id_agendamento", ondelete="SET NULL"), nullable=True)
    
    mensagem = Column(Text, nullable=False)
    data_envio = Column(DateTime(timezone=True), server_default=func.now())
    lida = Column(Boolean, default=False)

    tutor = relationship("Tutor")
    agendamento = relationship("Agendamento")