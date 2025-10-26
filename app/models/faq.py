from sqlalchemy import Column, Integer, Text, String
from app.db.base import Base

class Faq(Base):
    __tablename__ = "faq"

    id_faq = Column(Integer, primary_key=True, index=True)
    pergunta = Column(Text, nullable=False)
    resposta = Column(Text, nullable=False)
    categoria = Column(String(100), nullable=True)