"""
Modelo da tabela de transações (transactions).

Uma transação é um lançamento financeiro: um valor, numa data, associado
a uma conta e a uma categoria. É a tabela mais "central" do sistema —
os relatórios (Etapa 5) vão ser basicamente somas e agrupamentos dela.
"""
from datetime import date, datetime, timezone

from sqlalchemy import String, ForeignKey, Numeric, Date, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Transaction(Base):
    """Representa um lançamento financeiro (receita ou despesa)."""

    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    # Valor da transação. Não guardamos "sinal" (positivo/negativo) aqui —
    # o sinal é definido pelo TIPO da categoria associada (income/expense).
    # Isso evita inconsistência (ex: uma despesa com valor positivo).
    amount: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)

    description: Mapped[str | None] = mapped_column(String(255), nullable=True)

    transaction_date: Mapped[date] = mapped_column(Date, nullable=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )

    # --- Duas chaves estrangeiras nesta tabela ---
    account_id: Mapped[int] = mapped_column(ForeignKey("accounts.id"), nullable=False)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"), nullable=False)

    # --- Relationships correspondentes ---
    account: Mapped["Account"] = relationship(backref="transactions")
    category: Mapped["Category"] = relationship(backref="transactions")

    def __repr__(self) -> str:
        return f"<Transaction id={self.id} amount={self.amount} date={self.transaction_date}>"
