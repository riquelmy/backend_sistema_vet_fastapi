from pydantic import BaseModel, Field
from enum import Enum

class TipoTelefone(str, Enum):
    celular = "celular"
    residencial = "residencial"
    comercial = "comercial"

class TelefoneBase(BaseModel):
    numero: str = Field(..., min_length=10, max_length=15)
    tipo: TipoTelefone = TipoTelefone.celular

class TelefoneCreate(TelefoneBase):
    pass

class TelefoneResponse(TelefoneBase):
    id_telefone: int

    class Config:
        from_attributes = True