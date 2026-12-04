from fastapi import FastAPI
from app.database import Base, engine
from app.routers import categorias, produtos

Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Catálogo de Produtos", version="1.0.0")
app.include_router(categorias.router)
app.include_router(produtos.router)


@app.get("/health")
def health():
    return {"status": "ok"}
