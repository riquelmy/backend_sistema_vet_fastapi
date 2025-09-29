from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.db.base import Base
from sqlalchemy.orm import relationship 

class Veterinario(Base):
    __tablename__ = "veterinario"
    id_veterinario = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    crmv = Column(String, unique=True, index=True, nullable=False)
    especialidade = Column(String, nullable=True)
    senha_hash = Column(String, nullable=False)
    data_criacao = Column(DateTime(timezone=True), server_default=func.now())
    telefones = relationship("TelefoneVeterinario", back_populates="veterinario", cascade="all, delete-orphan")
