from sqlalchemy import Column, Integer, String, Date, Text, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base

class Exame(Base):
    __tablename__ = "exame"
    
    id_exame = Column(Integer, primary_key=True, index=True)
    id_prontuario = Column(Integer, ForeignKey("prontuario.id_prontuario", ondelete="CASCADE"), nullable=False)
    
    nome_exame = Column(String(150), nullable=False)
    data_solicitacao = Column(Date, default=func.current_date())
    data_resultado = Column(Date)
    resultados = Column(Text)
    anexo_url = Column(String(255))

    prontuario = relationship("Prontuario", back_populates="exames")