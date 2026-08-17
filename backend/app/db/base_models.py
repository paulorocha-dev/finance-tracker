"""
Este arquivo existe só para IMPORTAR todos os modelos em um único lugar.

Motivo: o Alembic (ferramenta de migrations que veremos a seguir) precisa
"enxergar" todos os modelos para saber quais tabelas devem existir no
banco. Se um modelo nunca for importado em lugar nenhum, o Alembic não
sabe que ele existe.

Nenhum código aqui é "executado" de fato — é só uma lista de imports.
"""
from app.db.base import Base  # noqa: F401
from app.models.user import User  # noqa: F401
from app.models.account import Account  # noqa: F401
from app.models.category import Category  # noqa: F401
from app.models.transaction import Transaction  # noqa: F401
