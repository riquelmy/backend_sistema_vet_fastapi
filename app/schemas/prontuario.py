from pydantic import BaseModel
from typing import Optional, List
from .exame import ExameResponse
from .vacina_aplicada import VacinaAplicadaResponse

class ProntuarioBase(BaseModel):
    observacoes_clinicas: Optional[str] = None
    diagnostico: Optional[str] = None
    tratamento_prescrito: Optional[str] = None

class ProntuarioCreate(ProntuarioBase):
    id_agendamento: int

class ProntuarioUpdate(ProntuarioBase):
    pass

class ProntuarioResponse(ProntuarioBase):
    id_prontuario: int
    id_agendamento: int
    exames: List[ExameResponse] = []
    vacinas_aplicadas: List[VacinaAplicadaResponse] = []
    
    class Config:
        from_attributes = True