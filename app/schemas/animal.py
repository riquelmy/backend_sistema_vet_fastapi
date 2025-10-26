from pydantic import BaseModel, Field
from datetime import date
from typing import Optional

class AnimalBase(BaseModel):
    nome: str = Field(..., min_length=2)
    especie: Optional[str] = None
    raca: Optional[str] = None
    data_nascimento: Optional[date] = None
    sexo: Optional[str] = None

class AnimalCreate(AnimalBase):
    pass

class AnimalResponse(AnimalBase):
    id_animal: int
    id_tutor: int

    class Config:
        from_attributes = True