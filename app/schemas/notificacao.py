from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class NotificacaoBase(BaseModel):
    mensagem: str
    lida: bool = False

class NotificacaoCreate(BaseModel):
    mensagem: str
    id_tutor: int
    id_agendamento: Optional[int] = None

class NotificacaoResponse(NotificacaoBase):
    id_notificacao: int
    id_tutor: int
    id_agendamento: Optional[int]
    data_envio: datetime
    
    class Config:
        from_attributes = True