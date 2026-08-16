"""
Configurações centrais da aplicação.

Usamos pydantic-settings para ler variáveis de ambiente de forma tipada e
validada. Isso evita o erro comum de espalhar `os.getenv()` por todo o
código: aqui, todas as configs vivem em um único lugar, com tipos definidos
e valores padrão explícitos.

Em produção, essas variáveis vêm do ambiente real (Render, Docker, etc).
Em desenvolvimento, vêm do arquivo `.env` (que NUNCA deve ir para o Git).
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # --- Aplicação ---
    APP_NAME: str = "Finance Tracker API"
    ENVIRONMENT: str = "development"  # development | production

    # --- Banco de dados ---
    # Formato: postgresql://usuario:senha@host:porta/nome_do_banco
    DATABASE_URL: str

    # --- Segurança / JWT ---
    SECRET_KEY: str  # chave usada para assinar os tokens JWT
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # token expira em 24h

    # --- CORS ---
    # Origens do frontend que podem chamar a API (ex: Next.js local ou em produção)
    CORS_ORIGINS: str = "http://localhost:3000"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def cors_origins_list(self) -> list[str]:
        """Transforma a string 'http://a.com,http://b.com' em uma lista."""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]


# Instância única (singleton) usada em toda a aplicação.
# Assim, o arquivo .env só é lido uma vez, na inicialização.
settings = Settings()
