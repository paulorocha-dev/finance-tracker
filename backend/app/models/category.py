"""
Modelo da tabela de categorias (categories).

Uma categoria classifica uma transação: "Alimentação", "Salário",
"Transporte", etc. Cada categoria também tem um "tipo" (receita ou
despesa), que usamos depois nos relatórios.
"""
import enum

from sqlalchemy import String, Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class CategoryType(str, enum.Enum):
    """Define se a categoria é usada em receitas ou despesas."""
    INCOME = "income"    # receita (ex: salário)
    EXPENSE = "expense"  # despesa (ex: alimentação)


class Category(Base):
    """Representa uma categoria de transação."""

    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    name: Mapped[str] = mapped_column(String(100), nullable=False)

    type: Mapped[CategoryType] = mapped_column(Enum(CategoryType), nullable=False)

    # Mesmo padrão de chave estrangeira que vimos em Account.
    # Aqui, porém, é opcional (nullable=True): categorias "globais" do
    # sistema (criadas por um admin) não pertencem a nenhum usuário
    # específico — qualquer usuário pode usá-las.
    owner_id: Mapped[int | None] = mapped_column(
        ForeignKey("users.id"), nullable=True
    )

    owner: Mapped["User | None"] = relationship(backref="categories")

    def __repr__(self) -> str:
        return f"<Category id={self.id} name={self.name} type={self.type}>"
