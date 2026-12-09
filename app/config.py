from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    db_connection_string: str = (
        "DRIVER={ODBC Driver 17 for SQL Server};SERVER=localhost;DATABASE=ExoApi;"
        "Trusted_Connection=yes;TrustServerCertificate=yes;"
    )
    jwt_key: str
    jwt_issuer: str = "ExoApi"
    jwt_audience: str = "ExoApi.Clients"
    jwt_expires_minutes: int = 60

    seed_admin_email: str | None = None
    seed_admin_senha: str | None = None

    @field_validator("jwt_key")
    @classmethod
    def chave_com_tamanho_minimo(cls, valor: str) -> str:
        if len(valor) < 32:
            raise ValueError("JWT_KEY deve ter pelo menos 32 caracteres.")
        return valor


settings = Settings()