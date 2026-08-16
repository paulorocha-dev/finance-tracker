"""
Ponto de entrada da aplicação FastAPI.

Este arquivo apenas MONTA a aplicação: cria a instância do FastAPI,
configura middlewares (CORS) e inclui os routers. A lógica de negócio
não vive aqui — ela fica organizada em app/api/routes/.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="API para gestão financeira pessoal: contas, categorias e transações.",
    version="0.1.0",
)

# CORS: por padrão, o navegador bloqueia chamadas de um domínio (frontend)
# para outro (backend) diferente. Aqui liberamos explicitamente as origens
# que podem consumir esta API (nosso frontend Next.js).
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["health"])
def health_check():
    """
    Endpoint simples de health check.

    Serve para:
    - Docker/orquestradores verificarem se o serviço está de pé
    - Confirmarmos rapidamente que a API está no ar durante o desenvolvimento
    """
    return {"status": "ok", "environment": settings.ENVIRONMENT}


# Nas próximas etapas, vamos incluir aqui os routers de autenticação,
# contas, categorias, transações e relatórios. Por exemplo:
#
# from app.api.routes import auth, accounts, categories, transactions, reports
# app.include_router(auth.router, prefix="/auth", tags=["auth"])
# app.include_router(accounts.router, prefix="/accounts", tags=["accounts"])
# ...
