from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class TutorCreate(BaseModel):
    nome: str = Field(..., min_length=3)
    email: EmailStr
    cpf: str = Field(..., min_length=11, max_length=11)
    senha: str = Field(..., min_length=6, max_length=72)

class TutorResponse(BaseModel):
    id_tutor: int
    nome: str
    email: EmailStr
    cpf: str
    data_criacao: datetime

    class Config:
        from_attributes = True