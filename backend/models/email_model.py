from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class EmailBase(BaseModel):
    id: int
    remetente: str
    assunto: str
    conteudo: str


class EmailCreate(EmailBase):
    pass


class EmailUpdate(BaseModel):
    remetente: Optional[str] = None
    assunto: Optional[str] = None
    conteudo: Optional[str] = None


class EmailResponse(EmailBase):
    id: int
    categoria: str | None = None
    resposta_automatica: str | None = None
    dt_envio: datetime

    class Config:
        orm_mode = True
