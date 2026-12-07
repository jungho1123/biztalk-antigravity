import sys
from pathlib import Path


# Match the import path used by "uvicorn main:app" from the backend directory.
sys.path.insert(0, str(Path(__file__).resolve().parent / "backend"))

from backend.main import app as backend_app


app = backend_app
