from pydantic import BaseModel
from typing import Optional
from datetime import date

class ExameBase(BaseModel):
    nome_exame: str
    data_resultado: Optional[date] = None
    resultados: Optional[str] = None
    anexo_url: Optional[str] = None

class ExameCreate(ExameBase):
    pass

class ExameResponse(ExameBase):
    id_exame: int
    id_prontuario: int
    data_solicitacao: date

    class Config:
        from_attributes = True