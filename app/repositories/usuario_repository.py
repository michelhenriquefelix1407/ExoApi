from app.database import linha_para_dict


class UsuarioRepository:
    def __init__(self, conn):
        self.conn = conn

    def buscar_por_email(self, email: str) -> dict | None:
        cur = self.conn.cursor()
        cur.execute(
            "SELECT Id AS id, Email AS email, SenhaHash AS senha_hash, Perfil AS perfil "
            "FROM dbo.Usuarios WHERE Email = ?",
            email,
        )
        linha = cur.fetchone()
        return linha_para_dict(cur, linha) if linha else None

    def criar(self, email: str, senha_hash: str, perfil: str) -> int:
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO dbo.Usuarios (Email, SenhaHash, Perfil) "
            "OUTPUT INSERTED.Id VALUES (?, ?, ?)",
            email,
            senha_hash,
            perfil,
        )
        return cur.fetchone()[0]