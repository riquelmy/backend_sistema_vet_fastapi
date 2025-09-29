import enum
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Enum as SQLAlchemyEnum
from sqlalchemy.orm import relationship
from app.db.base import Base

class TipoServicoEnum(enum.Enum):
    consulta = "consulta"
    vacina = "vacina"
    exame = "exame"
    retorno = "retorno"
    procedimento = "procedimento"

class StatusAgendamentoEnum(enum.Enum):
    agendado = "agendado"
    realizado = "realizado"
    cancelado = "cancelado"
    pendente = "pendente"


class Agendamento(Base):
    __tablename__ = "agendamento"

    id_agendamento = Column(Integer, primary_key=True, index=True)
    id_animal = Column(Integer, ForeignKey("animal.id_animal", ondelete="CASCADE"), nullable=False)
    id_veterinario = Column(Integer, ForeignKey("veterinario.id_veterinario", ondelete="SET NULL"), nullable=True)
    
    data_hora = Column(DateTime(timezone=True), nullable=False)
    
    tipo_servico = Column(SQLAlchemyEnum(TipoServicoEnum, name="tipo_servico"), nullable=False)
    status = Column(SQLAlchemyEnum(StatusAgendamentoEnum, name="status_agendamento"), nullable=False, default=StatusAgendamentoEnum.agendado)
    
    observacoes = Column(Text, nullable=True)

    animal = relationship("Animal")
    veterinario = relationship("Veterinario")

    prontuario = relationship("Prontuario", back_populates="agendamento", uselist=False, cascade="all, delete-orphan")
