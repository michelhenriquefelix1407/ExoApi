from app.database import linha_para_dict

# Constante fixa (não vem do usuário), então a montagem com f-string é segura
COLUNAS = (
    "Id AS id, Nome AS nome, Descricao AS descricao, DataInicio AS data_inicio, "
    "DataPrevisaoTermino AS data_previsao_termino, Status AS status, DataCriacao AS data_criacao"
)


class ProjetoRepository:
    def __init__(self, conn):
        self.conn = conn

    def listar(self) -> list[dict]:
        cur = self.conn.cursor()
        cur.execute(f"SELECT {COLUNAS} FROM dbo.Projetos ORDER BY Id")
        return [linha_para_dict(cur, linha) for linha in cur.fetchall()]

    def obter(self, projeto_id: int) -> dict | None:
        cur = self.conn.cursor()
        cur.execute(f"SELECT {COLUNAS} FROM dbo.Projetos WHERE Id = ?", projeto_id)
        linha = cur.fetchone()
        return linha_para_dict(cur, linha) if linha else None

    def criar(self, dados: dict) -> int:
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO dbo.Projetos (Nome, Descricao, DataInicio, DataPrevisaoTermino, Status) "
            "OUTPUT INSERTED.Id VALUES (?, ?, ?, ?, ?)",
            dados["nome"],
            dados["descricao"],
            dados["data_inicio"],
            dados["data_previsao_termino"],
            dados["status"],
        )
        return cur.fetchone()[0]

    def atualizar(self, projeto_id: int, dados: dict) -> bool:
        cur = self.conn.cursor()
        cur.execute(
            "UPDATE dbo.Projetos SET Nome = ?, Descricao = ?, DataInicio = ?, "
            "DataPrevisaoTermino = ?, Status = ? WHERE Id = ?",
            dados["nome"],
            dados["descricao"],
            dados["data_inicio"],
            dados["data_previsao_termino"],
            dados["status"],
            projeto_id,
        )
        return cur.rowcount > 0

    def excluir(self, projeto_id: int) -> bool:
        cur = self.conn.cursor()
        cur.execute("DELETE FROM dbo.Projetos WHERE Id = ?", projeto_id)
        return cur.rowcount > 0