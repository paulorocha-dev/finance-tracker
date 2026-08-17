"""
Configura a conexão com o banco de dados e fornece "sessões" para
os endpoints da API usarem.
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings

# A "engine" é o objeto que sabe COMO falar com o banco (endereço, driver, etc).
# Ela é criada uma única vez, quando a aplicação sobe.
engine = create_engine(settings.DATABASE_URL)

# SessionLocal é uma "fábrica de sessões". Uma sessão é como uma conversa
# temporária com o banco: você abre, faz suas operações (buscar, salvar,
# atualizar), e fecha. Cada requisição à API vai abrir sua própria sessão.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    """
    Fornece uma sessão de banco de dados para um endpoint, e garante que
    ela seja fechada no final — mesmo se der erro no meio do caminho.

    Vamos usar essa função em quase todo endpoint da API daqui pra frente.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
