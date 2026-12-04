from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class Categoria(Base):
    __tablename__ = "categorias"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nome: Mapped[str] = mapped_column(String(80), unique=True, nullable=False, index=True)
    descricao: Mapped[str | None] = mapped_column(String(255), nullable=True)

    produtos = relationship("Produto", back_populates="categoria")
