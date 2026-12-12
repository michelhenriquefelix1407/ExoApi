from fastapi import APIRouter, Depends

from app.database import get_db
from app.repositories.usuario_repository import UsuarioRepository
from app.schemas import LoginRequest, RegistroRequest, TokenResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/api/auth", tags=["Autenticação"])

ERRO_400 = {400: {"description": "Dados inválidos (e-mail mal formatado, senha curta, etc.)"}}


@router.post(
    "/registrar",
    status_code=201,
    summary="Cadastra um usuário comum",
    responses={
        **ERRO_400,
        409: {"description": "Já existe um usuário cadastrado com este e-mail"},
    },
)
def registrar(dados: RegistroRequest, conn=Depends(get_db)):
    AuthService(UsuarioRepository(conn)).registrar(dados)
    return {"mensagem": "Usuário cadastrado com sucesso."}


@router.post(
    "/login",
    response_model=TokenResponse,
    summary="Autentica e retorna um token JWT",
    responses={
        **ERRO_400,
        401: {"description": "E-mail ou senha inválidos"},
    },
)
def login(dados: LoginRequest, conn=Depends(get_db)):
    return AuthService(UsuarioRepository(conn)).login(dados)