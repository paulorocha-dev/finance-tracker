"""
Modelo da tabela de usuários.
"""
import enum
from datetime import datetime, timezone

from sqlalchemy import String, Enum, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class UserRole(str, enum.Enum):
    """
    Papéis (roles) possíveis de um usuário.

    Herdar de `str` além de `enum.Enum` é um truque comum: permite que o
    valor se comporte como texto normal (útil para salvar no banco e
    exibir em respostas JSON), mas ainda restrito a essas opções fixas.
    """
    USER = "user"
    ADMIN = "admin"


class User(Base):
    """Representa um usuário do sistema."""

    __tablename__ = "users"

    # --- Colunas ---
    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    name: Mapped[str] = mapped_column(String(100), nullable=False)

    # unique=True garante, a nível de banco, que não existam dois usuários
    # com o mesmo e-mail (a validação de formato de e-mail, por sua vez,
    # vai ficar a cargo do Pydantic, na camada de schemas).
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)

    # Nunca guardamos a senha em texto puro — sempre o HASH dela.
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)

    role: Mapped[UserRole] = mapped_column(
        Enum(UserRole), default=UserRole.USER, nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )

    def __repr__(self) -> str:
        # Isso só afeta como o objeto aparece quando você faz print(user)
        # ou olha ele no debugger — não afeta o banco nem a API.
        return f"<User id={self.id} email={self.email}>"
