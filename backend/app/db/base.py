"""
Base declarativa do SQLAlchemy.

Todo modelo de tabela do nosso banco (User, Account, Category, Transaction)
vai herdar desta classe `Base`. É assim que o SQLAlchemy sabe quais classes
Python representam tabelas reais do banco de dados.
"""
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Classe base para todos os modelos (tabelas) da aplicação."""
    pass
