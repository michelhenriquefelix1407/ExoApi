from app.exceptions import Conflito, NaoAutorizado
from app.repositories.usuario_repository import UsuarioRepository
from app.schemas import LoginRequest, RegistroRequest, TokenResponse
from app.security import criar_token, gerar_hash, verificar_senha


class AuthService:
    def __init__(self, usuarios: UsuarioRepository):
        self.usuarios = usuarios

    def registrar(self, dados: RegistroRequest) -> None:
        email = dados.email.strip().lower()

        if self.usuarios.buscar_por_email(email):
            raise Conflito("Já existe um usuário cadastrado com este e-mail.")

        # Quem se cadastra pela API recebe sempre o perfil "User"
        self.usuarios.criar(email, gerar_hash(dados.senha), "User")

    def login(self, dados: LoginRequest) -> TokenResponse:
        usuario = self.usuarios.buscar_por_email(dados.email.strip().lower())

        # Mesma mensagem para e-mail inexistente e senha errada (evita enumeração de usuários)
        senha_ok = usuario is not None and verificar_senha(dados.senha, usuario["senha_hash"])
        if not senha_ok:
            raise NaoAutorizado("E-mail ou senha inválidos.")

        token, expira_em = criar_token(usuario["id"], usuario["email"], usuario["perfil"])
        return TokenResponse(token=token, expira_em=expira_em)