from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, EmailStr, Field, model_validator

StatusProjeto = Literal["Planejado", "EmAndamento", "Concluido", "Cancelado"]

# bcrypt só considera os primeiros 72 bytes da senha, por isso o limite é 72
SENHA_MAX = 72


class RegistroRequest(BaseModel):
    email: EmailStr = Field(max_length=255)
    senha: str = Field(min_length=8, max_length=SENHA_MAX)


class LoginRequest(BaseModel):
    email: EmailStr = Field(max_length=255)
    senha: str = Field(min_length=1, max_length=SENHA_MAX)


class TokenResponse(BaseModel):
    token: str
    expira_em: datetime


class ProjetoRequest(BaseModel):
    nome: str = Field(min_length=3, max_length=150)
    descricao: str | None = Field(default=None, max_length=1000)
    data_inicio: date
    data_previsao_termino: date | None = None
    status: StatusProjeto = "Planejado"

    @model_validator(mode="after")
    def validar_datas(self):
        if self.data_previsao_termino and self.data_previsao_termino < self.data_inicio:
            raise ValueError("A previsão de término não pode ser anterior ao início.")
        return self


class ProjetoResponse(BaseModel):
    id: int
    nome: str
    descricao: str | None
    data_inicio: date
    data_previsao_termino: date | None
    status: str
    data_criacao: datetime