from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from .categoria import CategoriaOut


class ProdutoCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=120)
    sku: str = Field(min_length=2, max_length=40)
    descricao: str | None = Field(default=None, max_length=500)
    preco: float = Field(gt=0)
    estoque: int = Field(ge=0, default=0)
    ativo: bool = True
    categoria_id: int


class ProdutoUpdate(BaseModel):
    nome: str | None = Field(default=None, min_length=2, max_length=120)
    descricao: str | None = Field(default=None, max_length=500)
    preco: float | None = Field(default=None, gt=0)
    estoque: int | None = Field(default=None, ge=0)
    ativo: bool | None = None
    categoria_id: int | None = None


class ProdutoOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    nome: str
    sku: str
    descricao: str | None
    preco: float
    estoque: int
    ativo: bool
    categoria_id: int
    criado_em: datetime
    categoria: CategoriaOut | None = None


class ProdutoLista(BaseModel):
    itens: list[ProdutoOut]
    pagina: int
    limite: int
    total: int
