# F-002 — hexagonal-architecture-restructure

## Histórias de usuário
- U-001 — Como desenvolvedor, quero uma estrutura hexagonal com pastas controllers, services, repositories e models, para separar responsabilidades e facilitar a evolução do projeto.
- U-002 — Como desenvolvedor, quero que os endpoints e modelos atuais sejam movidos para essa estrutura, para que o código siga o padrão desde o início.
- U-003 — Como desenvolvedor, quero que o projeto continue funcionando após o refactor, para não regredir o scaffold.

## Critérios de aceite
> Critérios são registrados mecanicamente (AC-### → story → semântica técnica → dono T-###)
> — edite `criteria.reg` e reflita aqui por legibilidade ponto a ponto.

- AC-001 — [U-001] Existem as pastas `app/controllers/`, `app/services/`, `app/repositories/` e `app/models/` com pacotes Python (__init__.py).
- AC-002 — [U-002] O endpoint `GET /health` foi movido para `app/controllers/` e delega a um service em `app/services/`; `app/main.py` registra o router e o TestClient responde 200 com `{"status": "ok"}`.
- AC-003 — [U-002] `engine`, `SessionLocal` e `Base` foram movidos de `app/db.py` para `app/infrastructure/db.py`.
- AC-004 — [U-002] O modelo `Item` foi movido para `app/models/` e existe um repository em `app/repositories/` que usa `SessionLocal`.
- AC-005 — [U-002] O `alembic/env.py` importa `Base` e os modelos dos novos caminhos; a migração inicial `58652ec6d968` permanece consistente.
- AC-006 — [U-003] `pytest` roda a suíte completa com exit 0 via uv.

## Suposições (status: confirmada)
- A-001 — Layout hexagonal com pacotes sob `app/` (controllers/services/repositories/models) — confirmada
- A-002 — Escopo do refactor: mover `/health` e o modelo `Item` para a estrutura (estrutura real, não pastas vazias) — confirmada
- A-003 — `db.py` (engine/SessionLocal/Base) movido para a infraestrutura hexagonal (`app/infrastructure/`) — confirmada
- A-004 — Alembic continua funcionando com os novos caminhos de import — confirmada

## Perguntas em aberto
- (nenhuma)