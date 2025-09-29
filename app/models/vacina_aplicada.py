from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class VacinaAplicada(Base):
    __tablename__ = "vacina_aplicada"

    id_vacina_aplicada = Column(Integer, primary_key=True, index=True)
    id_prontuario = Column(Integer, ForeignKey("prontuario.id_prontuario", ondelete="CASCADE"), nullable=False)

    nome_vacina = Column(String(100), nullable=False)
    lote = Column(String(50))
    data_aplicacao = Column(Date, nullable=False)
    data_proxima_dose = Column(Date)

    prontuario = relationship("Prontuario", back_populates="vacinas_aplicadas")