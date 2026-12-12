from fastapi import APIRouter, Depends, Response

from app.database import get_db
from app.dependencies import exigir_admin, get_usuario_atual
from app.repositories.projeto_repository import ProjetoRepository
from app.schemas import ProjetoRequest, ProjetoResponse
from app.services.projeto_service import ProjetoService

# Todas as rotas exigem token válido
router = APIRouter(
    prefix="/api/projetos",
    tags=["Projetos"],
    dependencies=[Depends(get_usuario_atual)],
)

# Respostas comuns a todas as rotas protegidas
ERRO_401 = {401: {"description": "Token ausente, inválido ou expirado"}}
ERRO_400 = {400: {"description": "Dados inválidos (status fora da lista, datas incoerentes, etc.)"}}
ERRO_404 = {404: {"description": "Projeto não encontrado"}}


def _service(conn) -> ProjetoService:
    return ProjetoService(ProjetoRepository(conn))


@router.get(
    "",
    response_model=list[ProjetoResponse],
    summary="Lista todos os projetos",
    responses={**ERRO_401},
)
def listar(conn=Depends(get_db)):
    return _service(conn).listar()


@router.get(
    "/{projeto_id}",
    response_model=ProjetoResponse,
    summary="Obtém um projeto pelo Id",
    responses={**ERRO_401, **ERRO_404},
)
def obter(projeto_id: int, conn=Depends(get_db)):
    return _service(conn).obter(projeto_id)


@router.post(
    "",
    response_model=ProjetoResponse,
    status_code=201,
    summary="Cadastra um projeto",
    responses={**ERRO_400, **ERRO_401},
)
def criar(dados: ProjetoRequest, conn=Depends(get_db)):
    return _service(conn).criar(dados)


@router.put(
    "/{projeto_id}",
    status_code=204,
    response_class=Response,
    summary="Atualiza todos os dados de um projeto",
    responses={**ERRO_400, **ERRO_401, **ERRO_404},
)
def atualizar(projeto_id: int, dados: ProjetoRequest, conn=Depends(get_db)):
    _service(conn).atualizar(projeto_id, dados)
    return Response(status_code=204)


@router.delete(
    "/{projeto_id}",
    status_code=204,
    response_class=Response,
    summary="Exclui um projeto (somente Admin)",
    responses={
        **ERRO_401,
        403: {"description": "Usuário sem perfil Admin"},
        **ERRO_404,
    },
)
def excluir(projeto_id: int, conn=Depends(get_db), _admin: dict = Depends(exigir_admin)):
    _service(conn).excluir(projeto_id)
    return Response(status_code=204)