# API Catálogo de Produtos

Projeto 3/5 do portfólio de APIs REST em Python — nível **médio**.

API REST para catálogo de produtos e categorias, com paginação, filtros, busca, relacionamento entre entidades e estrutura em camadas.

## Stack
- Python 3.12 + FastAPI
- SQLAlchemy + SQLite (compatível com PostgreSQL)
- Pydantic v2
- Pytest
- Docker / Docker Compose

## Endpoints

### Categorias
| Método | Rota | Descrição |
|---|---|---|
| POST | `/categorias` | Cria categoria |
| GET | `/categorias` | Lista categorias |
| GET | `/categorias/{id}` | Detalha categoria |

### Produtos
| Método | Rota | Descrição |
|---|---|---|
| POST | `/produtos` | Cria produto |
| GET | `/produtos` | Lista com paginação/filtros |
| GET | `/produtos/{id}` | Detalha produto |
| PUT | `/produtos/{id}` | Atualiza produto |
| DELETE | `/produtos/{id}` | Remove produto |

Filtros de listagem: `?nome=`, `?categoria_id=`, `?preco_min=`, `?preco_max=`, `?ativo=true`, `?pagina=1`, `?limite=10`.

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

## Estrutura
```text
app/
  main.py
  database.py
  models/ (categoria.py, produto.py)
  schemas/ (categoria.py, produto.py)
  routers/ (categorias.py, produtos.py)
```
