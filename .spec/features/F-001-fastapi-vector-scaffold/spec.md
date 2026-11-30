# F-001 — fastapi-vector-scaffold

## Histórias de usuário
- U-001 — Como um desenvolvedor, quero um scaffold FastAPI pronto para rodar, para começar a construir uma API sem configuração inicial.
- U-002 — Como um desenvolvedor, quero um Postgres com pgvector no docker-compose, para armazenar e buscar vetores de forma nativa.
- U-003 — Como um desenvolvedor, quero ter testes de API, para garantir que o serviço responde como esperado.
- U-004 — Como um desenvolvedor, quero que o projeto use uv, SQLAlchemy e Alembic, para ter um ambiente reproduzível, ORM e migrações de schema.

## Critérios de aceite
> Critérios são registrados mecanicamente (AC-### → story → semântica técnica → dono T-###)
> — edite `criteria.reg` e reflita aqui por legibilidade ponto a ponto.

- AC-001 — [U-001] O projeto possui `pyproject.toml` com dependências FastAPI, uvicorn, SQLAlchemy e Alembic, gerenciado por uv (`uv.lock`), e um app com rota `/health`.
- AC-002 — [U-001] O app FastAPI responde 200 na rota `/health` via TestClient.
- AC-003 — [U-002] O `docker-compose.yaml` define um serviço Postgres 16 com a extensão pgvector habilitada via init SQL.
- AC-004 — [U-003] `pytest` roda os testes sem erro (exit 0) via uv.
- AC-005 — [U-004] SQLAlchemy está configurado: existe uma engine/base e um modelo de exemplo em `app/`.
- AC-006 — [U-004] Alembic está configurado (`alembic.ini` + `alembic/env.py`) e uma migração inicial existe.

## Suposições (status: confirmada)
- A-001 — Python 3.12 + pyproject.toml gerenciado por uv — confirmada
- A-002 — pgvector para extensão vetorial — confirmada
- A-003 — pytest + TestClient do FastAPI — confirmada
- A-004 — SQLAlchemy 2.x como ORM — confirmada
- A-005 — Alembic para migrações — confirmada

## Perguntas em aberto
- (nenhuma)