import os
from contextlib import asynccontextmanager
from datetime import datetime
from pathlib import Path
from secrets import token_urlsafe

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException
from starlette.middleware.trustedhost import TrustedHostMiddleware

from . import calendar_routes, library_routes, routes
from .calendar import GoogleCalendar
from .db import ROOT, open_database
from .domain import LONDON
from .toolkit import load_techniques
from .web import page


def create_app(database_path=None):
    path = Path(database_path or os.getenv("FIELDNOTES_DB", ROOT / "data" / "fieldnotes.sqlite3"))

    @asynccontextmanager
    async def lifespan(app):
        app.state.engine = open_database(path)
        app.state.techniques = load_techniques()
        app.state.calendar = GoogleCalendar()
        app.state.to_london_date = lambda timestamp: (
            datetime.fromisoformat(timestamp).astimezone(LONDON).date()
        )
        try:
            yield
        finally:
            app.state.engine.dispose()

    app = FastAPI(lifespan=lifespan, docs_url=None, redoc_url=None, openapi_url=None)
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1"])

    @app.middleware("http")
    async def browser_security(request: Request, call_next):
        cookie = request.cookies.get("fieldnotes_csrf")
        request.state.csrf = cookie or token_urlsafe(32)
        if request.method == "POST":
            try:
                length = int(request.headers.get("content-length", "0"))
            except ValueError:
                length = 0
            if not 0 < length <= 3 * 1024 * 1024:
                response = page(
                    request,
                    "error.html",
                    code=413,
                    message="The form is missing or exceeds the allowed size.",
                )
                response.status_code = 413
                return response
        response = await call_next(request)
        if not cookie and not request.url.path.startswith("/static/"):
            response.set_cookie(
                "fieldnotes_csrf",
                request.state.csrf,
                httponly=True,
                samesite="lax",
                path="/",
            )
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self'; "
            "object-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'self' https://accounts.google.com"
        )
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Referrer-Policy"] = "no-referrer"
        if not request.url.path.startswith("/static/"):
            response.headers["Cache-Control"] = "no-store"
        return response

    @app.exception_handler(HTTPException)
    async def http_error(request, exc):
        response = page(request, "error.html", code=exc.status_code, message=exc.detail)
        response.status_code = exc.status_code
        return response

    @app.exception_handler(RequestValidationError)
    async def validation_error(request, exc):
        response = page(
            request, "error.html", code=422, message="Check the date or record in the address."
        )
        response.status_code = 422
        return response

    app.mount("/static", StaticFiles(directory=ROOT / "app" / "static"), name="static")
    app.include_router(routes.router)
    app.include_router(library_routes.router)
    app.include_router(calendar_routes.router)
    return app


app = create_app()
