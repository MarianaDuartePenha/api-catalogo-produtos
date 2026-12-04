import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from app.database import Base, get_db
from app.main import app


@pytest.fixture()
def client():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Testing = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    Base.metadata.create_all(bind=engine)

    def override():
        db = Testing()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


def criar_categoria(client, nome="Eletrônicos"):
    r = client.post("/categorias", json={"nome": nome, "descricao": "desc"})
    assert r.status_code == 201
    return r.json()


def test_fluxo_produto(client):
    cat = criar_categoria(client)
    r = client.post("/produtos", json={
        "nome": "Mouse", "sku": "MOU-1", "preco": 99.9, "estoque": 10,
        "categoria_id": cat["id"], "ativo": True
    })
    assert r.status_code == 201
    prod = r.json()
    assert prod["categoria"]["nome"] == "Eletrônicos"

    r = client.get("/produtos", params={"nome": "Mou"})
    assert r.status_code == 200
    body = r.json()
    assert body["total"] == 1
    assert body["itens"][0]["sku"] == "MOU-1"

    r = client.put(f"/produtos/{prod['id']}", json={"preco": 79.9})
    assert r.status_code == 200
    assert float(r.json()["preco"]) == 79.9

    r = client.delete(f"/produtos/{prod['id']}")
    assert r.status_code == 204


def test_categoria_duplicada(client):
    criar_categoria(client, "Casa")
    r = client.post("/categorias", json={"nome": "Casa"})
    assert r.status_code == 409


def test_produto_categoria_invalida(client):
    r = client.post("/produtos", json={"nome": "Produto X", "sku": "X1", "preco": 10, "estoque": 1, "categoria_id": 999})
    assert r.status_code == 400
