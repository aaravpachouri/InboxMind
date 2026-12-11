"""Serve the built dashboard from the API origin so the session cookie stays same-site."""
from __future__ import annotations

from pathlib import Path

from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from gmail_agent.public_app import app

DIST = Path(__file__).resolve().parent.parent / "frontend_dist"

if (DIST / "assets").is_dir():
    app.mount("/assets", StaticFiles(directory=str(DIST / "assets")), name="static-assets")

# Drop the JSON-only root route so "/" can serve the dashboard.
app.router.routes = [
    route for route in app.router.routes
    if not (getattr(route, "path", None) == "/" and getattr(route, "name", "") == "root")
]


@app.get("/", include_in_schema=False)
def dashboard_index() -> FileResponse:
    return FileResponse(str(DIST / "index.html"))
