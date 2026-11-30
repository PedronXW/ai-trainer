import tomllib
from pathlib import Path

from sqlalchemy import Engine
from sqlalchemy.orm import DeclarativeBase

from app.db import Base, engine
from app.models import Item

ROOT = Path(__file__).resolve().parents[1]


def test_pyproject_declares_deps_and_uv_lock():
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text())
    deps = pyproject["project"]["dependencies"]
    for dep in ("fastapi", "uvicorn", "sqlalchemy", "alembic", "psycopg"):
        assert any(d.startswith(dep) for d in deps)
    assert (ROOT / "uv.lock").exists()


def test_docker_compose_defines_postgres16_with_pgvector():
    compose = (ROOT / "docker-compose.yaml").read_text()
    assert "pgvector/pgvector:pg16" in compose
    assert "${POSTGRES_PASSWORD:?" in compose
    assert "CREATE EXTENSION IF NOT EXISTS vector" in (ROOT / "config" / "init.sql").read_text()


def test_sqlalchemy_configured():
    assert isinstance(engine, Engine)
    assert issubclass(Base, DeclarativeBase)
    assert Item.__tablename__ == "items"
    assert "id" in Item.__table__.c
    assert "name" in Item.__table__.c


def test_alembic_configured_with_migration():
    assert (ROOT / "alembic.ini").exists()
    assert (ROOT / "alembic" / "env.py").exists()
    migration = ROOT / "alembic" / "versions" / "58652ec6d968_init_items.py"
    assert migration.exists()
    content = migration.read_text()
    assert "revision: str = '58652ec6d968'" in content
    assert "op.create_table(" in content and '"items"' in content