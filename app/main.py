import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.exceptions import AppError
from app.routers import auth, projetos
from app.seed import criar_admin_inicial
from fastapi.openapi.utils import get_openapi

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("exoapi")

@asynccontextmanager
async def lifespan(app: FastAPI):
    criar_admin_inicial()
    yield


app = FastAPI(
    title="ExoApi",
    version="1.0.0",
    description="API para gerenciamento de projetos",
    lifespan=lifespan,
)

app.include_router(auth.router)
app.include_router(projetos.router)

def _openapi_sem_422():
    """Gera a documentação sem o 422 padrão do FastAPI, já que a API responde 400."""
    if app.openapi_schema:
        return app.openapi_schema

    schema = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description,
        routes=app.routes,
    )

    for operacoes in schema.get("paths", {}).values():
        for operacao in operacoes.values():
            if isinstance(operacao, dict):
                operacao.get("responses", {}).pop("422", None)

    esquemas = schema.get("components", {}).get("schemas", {})
    esquemas.pop("HTTPValidationError", None)
    esquemas.pop("ValidationError", None)

    app.openapi_schema = schema
    return schema


app.openapi = _openapi_sem_422

@app.exception_handler(AppError)
async def tratar_erro_aplicacao(request: Request, exc: AppError):
    return JSONResponse(
        status_code=exc.status_code,
        content={"status": exc.status_code, "mensagem": exc.mensagem},
    )


@app.exception_handler(RequestValidationError)
async def tratar_dados_invalidos(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=400,
        content={
            "status": 400,
            "mensagem": "Dados inválidos.",
            "detalhes": [erro["msg"] for erro in exc.errors()],
        },
    )


@app.exception_handler(Exception)
async def tratar_erro_inesperado(request: Request, exc: Exception):
    # Detalhe técnico vai só para o log; o cliente recebe mensagem genérica
    logger.exception("Erro não tratado em %s %s", request.method, request.url.path)
    return JSONResponse(
        status_code=500,
        content={"status": 500, "mensagem": "Ocorreu um erro interno. Tente novamente mais tarde."},
    )