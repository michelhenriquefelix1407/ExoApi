from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

from app.config import settings

FATOR_CUSTO_BCRYPT = 12


def gerar_hash(senha: str) -> str:
    return bcrypt.hashpw(senha.encode("utf-8"), bcrypt.gensalt(FATOR_CUSTO_BCRYPT)).decode("utf-8")


def verificar_senha(senha: str, hash_salvo: str) -> bool:
    return bcrypt.checkpw(senha.encode("utf-8"), hash_salvo.encode("utf-8"))


def criar_token(usuario_id: int, email: str, perfil: str) -> tuple[str, datetime]:
    expira_em = datetime.now(timezone.utc) + timedelta(minutes=settings.jwt_expires_minutes)
    payload = {
        "sub": str(usuario_id),
        "email": email,
        "role": perfil,
        "iss": settings.jwt_issuer,
        "aud": settings.jwt_audience,
        "exp": expira_em,
    }
    token = jwt.encode(payload, settings.jwt_key, algorithm="HS256")
    return token, expira_em


def decodificar_token(token: str) -> dict:
    return jwt.decode(
        token,
        settings.jwt_key,
        algorithms=["HS256"],
        audience=settings.jwt_audience,
        issuer=settings.jwt_issuer,
    )