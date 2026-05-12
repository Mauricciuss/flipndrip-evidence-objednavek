from collections.abc import Generator
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import get_settings


class Base(DeclarativeBase):
    pass


settings = get_settings()


def _connect_args(database_url: str) -> dict[str, bool]:
    url = make_url(database_url)
    if url.get_backend_name() == "sqlite":
        return {"check_same_thread": False}
    return {}


def _ensure_database_directory(database_url: str) -> None:
    url = make_url(database_url)
    if url.get_backend_name() != "sqlite" or not url.database or url.database == ":memory:":
        return

    Path(url.database).parent.mkdir(parents=True, exist_ok=True)


engine = create_engine(
    settings.database_url,
    connect_args=_connect_args(settings.database_url),
)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def _execute_sqlite_script(script_path: Path) -> None:
    if not script_path.exists():
        raise RuntimeError(f"Database script not found: {script_path}")

    connection = engine.raw_connection()
    try:
        cursor = connection.cursor()
        cursor.executescript(script_path.read_text(encoding="utf-8"))
        connection.commit()
    finally:
        connection.close()


def _sqlite_table_has_rows(table_name: str) -> bool:
    connection = engine.raw_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(f'SELECT 1 FROM "{table_name}" LIMIT 1')
        return cursor.fetchone() is not None
    finally:
        connection.close()


def _initialize_sqlite_database() -> None:
    url = make_url(settings.database_url)
    if url.get_backend_name() != "sqlite":
        return

    project_root = Path(__file__).resolve().parents[2]
    _execute_sqlite_script(project_root / "db_swi.sql")
    if not _sqlite_table_has_rows("Objednavka"):
        _execute_sqlite_script(project_root / "db_swi_data.sql")


def create_database() -> None:
    _ensure_database_directory(settings.database_url)
    _initialize_sqlite_database()
    import app.persistence.models  # noqa: F401

    Base.metadata.create_all(bind=engine)


def get_session() -> Generator[Session, None, None]:
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
