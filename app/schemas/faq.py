from pydantic import BaseModel
from typing import Optional

class FaqBase(BaseModel):
    pergunta: str
    resposta: str
    categoria: Optional[str] = None

class FaqCreate(FaqBase):
    pass

class FaqResponse(FaqBase):
    id_faq: int
    
    class Config:
        from_attributes = True