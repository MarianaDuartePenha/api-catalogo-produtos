from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.categoria import Categoria
from app.schemas.categoria import CategoriaCreate, CategoriaOut

router = APIRouter(prefix="/categorias", tags=["categorias"])


@router.post("", response_model=CategoriaOut, status_code=201)
def criar(payload: CategoriaCreate, db: Session = Depends(get_db)):
    if db.query(Categoria).filter(Categoria.nome == payload.nome).first():
        raise HTTPException(status_code=409, detail="Categoria já existe")
    obj = Categoria(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("", response_model=list[CategoriaOut])
def listar(db: Session = Depends(get_db)):
    return db.query(Categoria).order_by(Categoria.nome).all()


@router.get("/{categoria_id}", response_model=CategoriaOut)
def buscar(categoria_id: int, db: Session = Depends(get_db)):
    obj = db.get(Categoria, categoria_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Categoria não encontrada")
    return obj
