from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime
from .telefone import TelefoneCreate, TelefoneResponse

class VeterinarioCreate(BaseModel):
    nome: str = Field(..., min_length=3)
    email: EmailStr
    crmv: str
    especialidade: Optional[str] = None
    senha: str = Field(..., min_length=6, max_length=72)
    telefones: Optional[List[TelefoneCreate]] = None 
class VeterinarioResponse(BaseModel):
    id_veterinario: int
    nome: str
    email: EmailStr
    crmv: str
    especialidade: Optional[str] = None
    data_criacao: datetime
    telefones: List[TelefoneResponse] = []

    class Config:
        from_attributes = True