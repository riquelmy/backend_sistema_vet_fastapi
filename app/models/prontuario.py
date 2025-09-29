from sqlalchemy import Column, Integer, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class Prontuario(Base):
    __tablename__ = "prontuario"

    id_prontuario = Column(Integer, primary_key=True, index=True)
    id_agendamento = Column(Integer, ForeignKey("agendamento.id_agendamento", ondelete="CASCADE"), unique=True, nullable=False)
    
    observacoes_clinicas = Column(Text)
    diagnostico = Column(Text)
    tratamento_prescrito = Column(Text)

    agendamento = relationship("Agendamento", back_populates="prontuario")

    exames = relationship("Exame", back_populates="prontuario", cascade="all, delete-orphan")
    vacinas_aplicadas = relationship("VacinaAplicada", back_populates="prontuario", cascade="all, delete-orphan")