import tomllib
from pathlib import Path

from sqlalchemy import Engine
from sqlalchemy.orm import DeclarativeBase

from app.infrastructure.db import Base, SessionLocal, engine
from app.models.item import Item
from app.repositories.item_repository import ItemRepository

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


def test_hexagonal_package_layout_exists():
    for sub in ("controllers", "services", "repositories", "models"):
        pkg = ROOT / "app" / sub
        assert pkg.is_dir()
        assert (pkg / "__init__.py").is_file()


def test_db_infrastructure_moved():
    assert isinstance(engine, Engine)
    assert issubclass(Base, DeclarativeBase)
    assert callable(SessionLocal)


def test_item_model_moved_to_models():
    assert Item.__tablename__ == "items"
    assert "id" in Item.__table__.c
    assert "name" in Item.__table__.c


def test_item_repository_exists():
    repo = ItemRepository()
    assert hasattr(repo, "list")
    assert hasattr(repo, "get")
    assert hasattr(repo, "create")


def test_health_moved_to_controller_and_service():
    controller = ROOT / "app" / "controllers" / "health.py"
    service = ROOT / "app" / "services" / "health_service.py"
    assert controller.is_file()
    assert service.is_file()


def test_alembic_configured_with_new_imports():
    assert (ROOT / "alembic.ini").exists()
    env = (ROOT / "alembic" / "env.py").read_text()
    assert "app.infrastructure.db" in env
    assert "app.models" in env
    migration = ROOT / "alembic" / "versions" / "58652ec6d968_init_items.py"
    assert migration.exists()
    content = migration.read_text()
    assert "revision: str = '58652ec6d968'" in content
    assert "op.create_table(" in content and '"items"' in content