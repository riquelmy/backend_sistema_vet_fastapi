import enum
from sqlalchemy import Column, Integer, String, ForeignKey, Enum as SQLAlchemyEnum
from sqlalchemy.orm import relationship
from app.db.base import Base

class TipoTelefoneEnum(enum.Enum):
    celular = "celular"
    residencial = "residencial"
    comercial = "comercial"

class TelefoneTutor(Base):
    __tablename__ = "telefone_tutor"
    id_telefone = Column(Integer, primary_key=True, index=True)
    id_tutor = Column(Integer, ForeignKey("tutor.id_tutor", ondelete="CASCADE"), nullable=False)
    numero = Column(String(20), nullable=False)
    tipo = Column(SQLAlchemyEnum(TipoTelefoneEnum, name="tipo_telefone"), default=TipoTelefoneEnum.celular)
    
    tutor = relationship("Tutor", back_populates="telefones")

class TelefoneVeterinario(Base):
    __tablename__ = "telefone_veterinario"
    id_telefone = Column(Integer, primary_key=True, index=True)
    id_veterinario = Column(Integer, ForeignKey("veterinario.id_veterinario", ondelete="CASCADE"), nullable=False)
    numero = Column(String(20), nullable=False)
    tipo = Column(SQLAlchemyEnum(TipoTelefoneEnum, name="tipo_telefone"), default=TipoTelefoneEnum.celular)

    veterinario = relationship("Veterinario", back_populates="telefones")