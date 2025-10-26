from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class Animal(Base):
    __tablename__ = "animal"
    id_animal = Column(Integer, primary_key=True, index=True)
    id_tutor = Column(Integer, ForeignKey("tutor.id_tutor", ondelete="CASCADE"))
    nome = Column(String(100), nullable=False)
    especie = Column(String(50))
    raca = Column(String(50))
    data_nascimento = Column(Date)
    sexo = Column(String(10))

    tutor = relationship("Tutor", back_populates="animais")