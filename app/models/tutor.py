from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.db.base import Base

class Tutor(Base):
    __tablename__ = "tutor"
    id_tutor = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    cpf = Column(String, unique=True, index=True, nullable=False)
    senha_hash = Column(String, nullable=False)
    data_criacao = Column(DateTime(timezone=True), server_default=func.now())