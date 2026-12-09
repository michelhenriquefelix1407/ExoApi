import jwt
from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.exceptions import NaoAutorizado, Proibido
from app.security import decodificar_token

# auto_error=False para tratar o erro pelo nosso padrão de resposta
bearer = HTTPBearer(auto_error=False)


def get_usuario_atual(
    credenciais: HTTPAuthorizationCredentials | None = Depends(bearer),
) -> dict:
    if credenciais is None:
        raise NaoAutorizado("Token não informado.")
    try:
        payload = decodificar_token(credenciais.credentials)
    except jwt.InvalidTokenError:
        raise NaoAutorizado("Token inválido ou expirado.")

    return {"id": int(payload["sub"]), "email": payload["email"], "perfil": payload["role"]}


def exigir_admin(usuario: dict = Depends(get_usuario_atual)) -> dict:
    if usuario["perfil"] != "Admin":
        raise Proibido("Apenas administradores podem excluir projetos.")
    return usuario