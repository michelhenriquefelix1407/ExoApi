from app.exceptions import RecursoNaoEncontrado
from app.repositories.projeto_repository import ProjetoRepository
from app.schemas import ProjetoRequest, ProjetoResponse


def _campos(dados: ProjetoRequest) -> dict:
    descricao = dados.descricao.strip() if dados.descricao else None
    return {
        "nome": dados.nome.strip(),
        "descricao": descricao or None,
        "data_inicio": dados.data_inicio,
        "data_previsao_termino": dados.data_previsao_termino,
        "status": dados.status,
    }


class ProjetoService:
    def __init__(self, projetos: ProjetoRepository):
        self.projetos = projetos

    def listar(self) -> list[ProjetoResponse]:
        return [ProjetoResponse(**p) for p in self.projetos.listar()]

    def obter(self, projeto_id: int) -> ProjetoResponse:
        return ProjetoResponse(**self._buscar_ou_falhar(projeto_id))

    def criar(self, dados: ProjetoRequest) -> ProjetoResponse:
        novo_id = self.projetos.criar(_campos(dados))
        return self.obter(novo_id)

    def atualizar(self, projeto_id: int, dados: ProjetoRequest) -> None:
        self._buscar_ou_falhar(projeto_id)
        self.projetos.atualizar(projeto_id, _campos(dados))

    def excluir(self, projeto_id: int) -> None:
        if not self.projetos.excluir(projeto_id):
            raise RecursoNaoEncontrado(f"Projeto com Id {projeto_id} não encontrado.")

    def _buscar_ou_falhar(self, projeto_id: int) -> dict:
        projeto = self.projetos.obter(projeto_id)
        if projeto is None:
            raise RecursoNaoEncontrado(f"Projeto com Id {projeto_id} não encontrado.")
        return projeto