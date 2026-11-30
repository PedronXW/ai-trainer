# F-001 — fastapi-vector-scaffold

Scaffold inicial do projeto AI Trainer: FastAPI + Postgres com pgvector, SQLAlchemy e Alembic, gerenciado por uv, com docker-compose.

## Critérios de aceite implementados

- **AC-001** — `pyproject.toml` declara `fastapi`, `uvicorn`, `sqlalchemy` e `alembic`; projeto gerenciado por uv com `uv.lock`; `app/main.py` expõe `GET /health` retornando 200. *(U-001, U-004)*
- **AC-002** — `TestClient` responde 200 em `GET /health` com `{"status": "ok"}`. *(U-001)*
- **AC-003** — `docker-compose.yaml` define `pgvector/pgvector:pg16` e `config/init.sql` habilita a extensão `vector`. *(U-002)*
- **AC-004** — `pytest` roda a suíte com exit 0 via uv. *(U-003)*
- **AC-005** — SQLAlchemy 2.x configurado: `app/db.py` (engine + `Base`) e `app/models.py` (modelo `Item`). *(U-004)*
- **AC-006** — Alembic configurado (`alembic.ini`, `alembic/env.py`) com migração inicial `58652ec6d968` criando a tabela `items`. *(U-004)*

## Como rodar

```bash
# Ambiente + dependências (uv)
uv sync

# API
uv run uvicorn app.main:app --reload

# Postgres + pgvector
docker compose up -d

# Migrações
uv run alembic revision --autogenerate -m "descricao"
uv run alembic upgrade head

# Testes
uv run pytest -q
```