"""Shared template and static-file configuration for the HTML frontend."""

from pathlib import Path

from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates


# Resolve from this module so template loading does not depend on cwd.
FRONTEND_DIR = Path(__file__).resolve().parents[2] / "fe"
static_files = StaticFiles(directory=FRONTEND_DIR / "static")
templates = Jinja2Templates(directory=FRONTEND_DIR / "templates")
