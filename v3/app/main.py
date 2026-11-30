from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, RedirectResponse

from app.api.v1 import auth, clients, tarifs
from app.core.security import require_secret
from app.db.database import init_db

PREFIX = "/api/v1"


@asynccontextmanager
async def lifespan(_):
    require_secret()
    init_db()
    yield


app = FastAPI(
    title="Управление клиентами и тарифами",
    version="2.0",
    docs_url=f"{PREFIX}/docs",
    redoc_url=f"{PREFIX}/redoc",
    openapi_url=f"{PREFIX}/openapi.json",
    swagger_ui_oauth2_redirect_url=f"{PREFIX}/docs/oauth2-redirect",
    lifespan=lifespan,
)


@app.get("/", include_in_schema=False)
@app.get("/docs", include_in_schema=False)
def swagger_redirect():
    return RedirectResponse(app.docs_url)


@app.exception_handler(RequestValidationError)
async def validation_error(_, exception):
    detail = [
        {"loc": error["loc"], "msg": error["msg"], "type": error["type"]}
        for error in exception.errors()
    ]
    return JSONResponse({"detail": detail}, status_code=422)


app.include_router(auth.router, prefix=PREFIX)
app.include_router(tarifs.router, prefix=PREFIX)
app.include_router(clients.router, prefix=PREFIX)
