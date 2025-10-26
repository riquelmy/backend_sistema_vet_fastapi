from pydantic import BaseModel
from typing import Optional
from datetime import date

class VacinaAplicadaBase(BaseModel):
    nome_vacina: str
    data_aplicacao: date
    lote: Optional[str] = None
    data_proxima_dose: Optional[date] = None

class VacinaAplicadaCreate(VacinaAplicadaBase):
    pass

class VacinaAplicadaResponse(VacinaAplicadaBase):
    id_vacina_aplicada: int
    id_prontuario: int
    
    class Config:
        from_attributes = True