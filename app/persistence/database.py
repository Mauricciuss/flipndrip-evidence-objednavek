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
    database_path = _sqlite_database_path(database_url)
    if database_path is None:
        return

    database_path.parent.mkdir(parents=True, exist_ok=True)


def _sqlite_database_path(database_url: str) -> Path | None:
    url = make_url(database_url)
    if url.get_backend_name() != "sqlite" or not url.database or url.database == ":memory:":
        return None

    return Path(url.database)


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


def _initialize_sqlite_database() -> None:
    project_root = Path(__file__).resolve().parents[2]
    database_dir = project_root / "database"
    _execute_sqlite_script(database_dir / "schema.sql")
    _execute_sqlite_script(database_dir / "seed.sql")


def create_database() -> None:
    _ensure_database_directory(settings.database_url)

    database_path = _sqlite_database_path(settings.database_url)
    if database_path is not None:
        if not database_path.exists():
            _initialize_sqlite_database()
        return

    import app.persistence.models  # noqa: F401

    Base.metadata.create_all(bind=engine)


def get_session() -> Generator[Session, None, None]:
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
