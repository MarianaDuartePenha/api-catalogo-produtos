from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.produto import Produto
from app.models.categoria import Categoria
from app.schemas.produto import ProdutoCreate, ProdutoUpdate, ProdutoOut, ProdutoLista

router = APIRouter(prefix="/produtos", tags=["produtos"])


def _get_or_404(db: Session, produto_id: int) -> Produto:
    obj = db.get(Produto, produto_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return obj


@router.post("", response_model=ProdutoOut, status_code=201)
def criar(payload: ProdutoCreate, db: Session = Depends(get_db)):
    if not db.get(Categoria, payload.categoria_id):
        raise HTTPException(status_code=400, detail="Categoria inválida")
    if db.query(Produto).filter(Produto.sku == payload.sku).first():
        raise HTTPException(status_code=409, detail="SKU já cadastrado")
    obj = Produto(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("", response_model=ProdutoLista)
def listar(
    nome: str | None = None,
    categoria_id: int | None = None,
    preco_min: float | None = Query(default=None, ge=0),
    preco_max: float | None = Query(default=None, ge=0),
    ativo: bool | None = None,
    pagina: int = Query(default=1, ge=1),
    limite: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    q = db.query(Produto)
    if nome:
        q = q.filter(Produto.nome.ilike(f"%{nome}%"))
    if categoria_id is not None:
        q = q.filter(Produto.categoria_id == categoria_id)
    if preco_min is not None:
        q = q.filter(Produto.preco >= preco_min)
    if preco_max is not None:
        q = q.filter(Produto.preco <= preco_max)
    if ativo is not None:
        q = q.filter(Produto.ativo == ativo)

    total = q.count()
    itens = q.order_by(Produto.id.desc()).offset((pagina - 1) * limite).limit(limite).all()
    return ProdutoLista(itens=itens, pagina=pagina, limite=limite, total=total)


@router.get("/{produto_id}", response_model=ProdutoOut)
def buscar(produto_id: int, db: Session = Depends(get_db)):
    return _get_or_404(db, produto_id)


@router.put("/{produto_id}", response_model=ProdutoOut)
def atualizar(produto_id: int, payload: ProdutoUpdate, db: Session = Depends(get_db)):
    obj = _get_or_404(db, produto_id)
    dados = payload.model_dump(exclude_unset=True)
    if "categoria_id" in dados and not db.get(Categoria, dados["categoria_id"]):
        raise HTTPException(status_code=400, detail="Categoria inválida")
    for k, v in dados.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{produto_id}", status_code=204)
def remover(produto_id: int, db: Session = Depends(get_db)):
    obj = _get_or_404(db, produto_id)
    db.delete(obj)
    db.commit()
