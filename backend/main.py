import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from routers import convert


FRONTEND_DIR = Path(__file__).resolve().parents[1] / "frontend"

app = FastAPI(title="업무 말투 변환기")

if not os.getenv("VERCEL"):
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["null"],  # Local pages opened directly as file://.
        allow_origin_regex=r"http://(?:localhost|127\.0\.0\.1)(?::\d+)?",
        allow_methods=["POST"],
        allow_headers=["Content-Type"],
    )

app.include_router(convert.router, prefix="/api")


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=FileResponse, include_in_schema=False)
async def index() -> FileResponse:
    return FileResponse(FRONTEND_DIR / "index.html")


app.mount("/css", StaticFiles(directory=FRONTEND_DIR / "css"), name="css")
app.mount("/js", StaticFiles(directory=FRONTEND_DIR / "js"), name="js")
