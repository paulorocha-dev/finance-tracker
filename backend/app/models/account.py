"""
Modelo da tabela de contas (accounts).

Uma "conta" representa uma carteira/conta bancária do usuário — ex:
"Nubank", "Carteira", "Poupança Itaú". Toda transação vai pertencer a
uma conta específica.
"""
from sqlalchemy import String, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Account(Base):
    """Representa uma conta/carteira financeira pertencente a um usuário."""

    __tablename__ = "accounts"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    name: Mapped[str] = mapped_column(String(100), nullable=False)

    # Saldo inicial da conta, quando ela foi cadastrada. O saldo ATUAL vai
    # ser calculado somando as transações (não vamos guardar um "saldo
    # atual" fixo no banco, pra evitar que ele fique dessincronizado).
    initial_balance: Mapped[float] = mapped_column(Numeric(12, 2), default=0)

    # --- Chave estrangeira ---
    # Este campo guarda o ID do usuário DONO desta conta. É o "link" entre
    # as tabelas `accounts` e `users` que vimos no diagrama.
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    # --- Relationship ---
    # Isso NÃO cria uma coluna nova no banco. É um recurso do SQLAlchemy
    # que permite, no código Python, fazer `minha_conta.owner` e já receber
    # o objeto User completo (em vez de só o número do owner_id).
    # O SQLAlchemy monta essa busca sozinho, usando o owner_id por trás dos panos.
    owner: Mapped["User"] = relationship(backref="accounts")

    def __repr__(self) -> str:
        return f"<Account id={self.id} name={self.name} owner_id={self.owner_id}>"
