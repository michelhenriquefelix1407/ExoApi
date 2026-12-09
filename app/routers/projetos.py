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


def _service(conn) -> ProjetoService:
    return ProjetoService(ProjetoRepository(conn))


@router.get("", response_model=list[ProjetoResponse], summary="Lista todos os projetos")
def listar(conn=Depends(get_db)):
    return _service(conn).listar()


@router.get("/{projeto_id}", response_model=ProjetoResponse, summary="Obtém um projeto pelo Id")
def obter(projeto_id: int, conn=Depends(get_db)):
    return _service(conn).obter(projeto_id)


@router.post("", response_model=ProjetoResponse, status_code=201, summary="Cadastra um projeto")
def criar(dados: ProjetoRequest, conn=Depends(get_db)):
    return _service(conn).criar(dados)


@router.put("/{projeto_id}", status_code=204, response_class=Response,
            summary="Atualiza todos os dados de um projeto")
def atualizar(projeto_id: int, dados: ProjetoRequest, conn=Depends(get_db)):
    _service(conn).atualizar(projeto_id, dados)
    return Response(status_code=204)


@router.delete("/{projeto_id}", status_code=204, response_class=Response,
               summary="Exclui um projeto (somente Admin)")
def excluir(projeto_id: int, conn=Depends(get_db), _admin: dict = Depends(exigir_admin)):
    _service(conn).excluir(projeto_id)
    return Response(status_code=204)