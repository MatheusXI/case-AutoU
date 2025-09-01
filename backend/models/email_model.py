from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class EmailBase(BaseModel):
    id: int
    remetente: str
    assunto: str
    conteudo: str
    dt_envio: str

    @classmethod
    def from_dict(cls, data: dict):
        # converter datetime para string YYYY-MM-DD
        dt = data.get("dt_envio")
        if isinstance(dt, datetime):
            data["dt_envio"] = dt.strftime("%Y-%m-%d")
        return cls(**data)

class EmailCreate(BaseModel):
    remetente:str
    assunto: str
    conteudo: str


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
