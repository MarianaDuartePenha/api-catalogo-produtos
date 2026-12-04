# API de Catálogo de Produtos

Projeto de API REST para cadastro de categorias e produtos. Aqui eu quis praticar uma organização um pouco melhor do código (separando rotas, schemas e models), além de filtros e paginação na listagem.

## Funcionalidades
- Cadastro e consulta de categorias
- CRUD de produtos
- Filtro por nome, categoria, faixa de preço e status (`ativo`)
- Paginação (`pagina` e `limite`)

## Endpoints principais
Categorias:
- `POST /categorias`
- `GET /categorias`
- `GET /categorias/{id}`

Produtos:
- `POST /produtos`
- `GET /produtos?nome=&categoria_id=&preco_min=&preco_max=&ativo=&pagina=1&limite=10`
- `GET /produtos/{id}`
- `PUT /produtos/{id}`
- `DELETE /produtos/{id}`

## Stack
Python, FastAPI, SQLAlchemy, SQLite (dá pra adaptar para PostgreSQL), Pydantic, Pytest, Docker Compose.

## Como rodar
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Testes
```bash
pytest -q
```
