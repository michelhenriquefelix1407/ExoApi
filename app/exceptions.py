class AppError(Exception):
    status_code = 500

    def __init__(self, mensagem: str):
        super().__init__(mensagem)
        self.mensagem = mensagem


class RecursoNaoEncontrado(AppError):
    status_code = 404


class Conflito(AppError):
    status_code = 409


class NaoAutorizado(AppError):
    status_code = 401


class Proibido(AppError):
    status_code = 403