from app.config import settings
from app.database import transacao
from app.repositories.usuario_repository import UsuarioRepository
from app.security import gerar_hash


def criar_admin_inicial() -> None:
    """Cria o administrador a partir do .env, caso ainda não exista."""
    if not settings.seed_admin_email or not settings.seed_admin_senha:
        return

    email = settings.seed_admin_email.strip().lower()
    with transacao() as conn:
        repo = UsuarioRepository(conn)
        if repo.buscar_por_email(email):
            return
        repo.criar(email, gerar_hash(settings.seed_admin_senha), "Admin")