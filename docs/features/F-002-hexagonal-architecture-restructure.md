# F-002 — hexagonal-architecture-restructure

Refactor do scaffold para arquitetura hexagonal: separação em `controllers`, `services`, `repositories` e `models`, com a infraestrutura (engine/Session/Base) isolada em `app/infrastructure/`.

## Critérios de aceite implementados

- **AC-001** — Pastas `app/controllers/`, `app/services/`, `app/repositories/` e `app/models/` existem como pacotes Python com `__init__.py`. *(U-001)*
- **AC-002** — `GET /health` movido para `app/controllers/health.py`, delegando ao `HealthService` em `app/services/health_service.py`; `app/main.py` registra o router via `include_router`; `TestClient` responde 200 com `{"status": "ok"}`. *(U-002)*
- **AC-003** — `engine`, `SessionLocal` e `Base` movidos de `app/db.py` para `app/infrastructure/db.py`. *(U-002)*
- **AC-004** — Modelo `Item` movido para `app/models/item.py`; repository `ItemRepository` em `app/repositories/item_repository.py` (list/get/create) usando `SessionLocal`. *(U-002)*
- **AC-005** — `alembic/env.py` importa `Base` e o modelo dos novos caminhos (`app.infrastructure.db`, `app.models`); migração inicial `58652ec6d968` gera SQL válido (`CREATE TABLE items`). *(U-002)*
- **AC-006** — Suíte completa (`9 testes`) passa com exit 0 via `uv run pytest`. *(U-003)*

## Nota de segurança

- `app/infrastructure/db.py` exige `DATABASE_URL` do ambiente (fail-fast sem fallback de credencial). `tests/conftest.py` define um valor de desenvolvimento para os testes.

## Estrutura resultante

```
app/
├── main.py                  # composition root (FastAPI + include_router)
├── controllers/
│   └── health.py            # rotas HTTP (adapters)
├── services/
│   └── health_service.py    # lógica de aplicação
├── repositories/
│   └── item_repository.py   # acesso a dados (SQLAlchemy)
├── models/
│   └── item.py              # entidade/ORM Item
└── infrastructure/
    ├── db.py                # engine, SessionLocal, Base
```