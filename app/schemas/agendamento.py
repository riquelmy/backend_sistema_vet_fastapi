from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from enum import Enum

class TipoServico(str, Enum):
    consulta = "consulta"
    vacina = "vacina"
    exame = "exame"
    retorno = "retorno"
    procedimento = "procedimento"

class StatusAgendamento(str, Enum):
    agendado = "agendado"
    realizado = "realizado"
    cancelado = "cancelado"
    pendente = "pendente"

class AgendamentoCreate(BaseModel):
    id_animal: int
    id_veterinario: Optional[int] = None
    data_hora: datetime
    tipo_servico: TipoServico
    observacoes: Optional[str] = None

class AgendamentoResponse(BaseModel):
    id_agendamento: int
    id_animal: int
    id_veterinario: Optional[int]
    data_hora: datetime
    tipo_servico: TipoServico
    status: StatusAgendamento
    observacoes: Optional[str] = None
    
    class Config:
        from_attributes = True