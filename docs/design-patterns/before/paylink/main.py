from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from paylink.core.config import settings
from paylink.core.database import create_database_objects, engine
from paylink.core.errors import (
    ConflictError, InsufficientFundsError, IntegrationUnavailableError,
    NotFoundError, UnsupportedFeeRuleError, ValidationError,
)
from paylink.modules import model_registry  # noqa: F401 - registers ORM models
from paylink.modules.accounts.router import router as accounts_router
from paylink.modules.catalog.router import router as catalog_router
from paylink.modules.fees.router import router as fees_router
from paylink.modules.payments.router import router as payments_router
from paylink.modules.payments.refund_router import router as refunds_router
from paylink.modules.wallet.router import router as wallet_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    if settings.auto_create_database_objects:
        await create_database_objects()
    yield
    await engine.dispose()


app = FastAPI(
    title="PayLink Backend",
    version="0.1.0",
    description=(
        "Hexagonal modular-monolith backend. Local biller mode is simulated; "
        "real provider contracts are intentionally not fabricated."
    ),
    lifespan=lifespan,
)


@app.exception_handler(NotFoundError)
async def not_found_handler(request: Request, exc: NotFoundError):
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.exception_handler(ValidationError)
async def validation_handler(request: Request, exc: ValidationError):
    return JSONResponse(status_code=422, content={"detail": str(exc)})


@app.exception_handler(InsufficientFundsError)
async def insufficient_funds_handler(request: Request, exc: InsufficientFundsError):
    return JSONResponse(status_code=409, content={"detail": str(exc)})


@app.exception_handler(ConflictError)
async def conflict_handler(request: Request, exc: ConflictError):
    return JSONResponse(status_code=409, content={"detail": str(exc)})


@app.exception_handler(IntegrationUnavailableError)
async def integration_handler(request: Request, exc: IntegrationUnavailableError):
    return JSONResponse(status_code=503, content={"detail": str(exc)})


@app.exception_handler(UnsupportedFeeRuleError)
async def fee_rule_handler(request: Request, exc: UnsupportedFeeRuleError):
    return JSONResponse(status_code=501, content={"detail": str(exc)})


@app.exception_handler(IntegrityError)
async def integrity_handler(request: Request, exc: IntegrityError):
    return JSONResponse(
        status_code=409,
        content={"detail": "The request conflicts with an existing record or relationship"},
    )


@app.get("/health/live", tags=["Health"])
async def liveness():
    return {"status": "alive"}


@app.get("/health/ready", tags=["Health"])
async def readiness():
    from paylink.core.database import engine
    async with engine.connect() as connection:
        await connection.execute(text("SELECT 1"))
    return {"status": "ready"}


app.include_router(accounts_router, prefix="/api/v1")
app.include_router(wallet_router, prefix="/api/v1")
app.include_router(catalog_router, prefix="/api/v1")
app.include_router(payments_router, prefix="/api/v1")
app.include_router(refunds_router, prefix="/api/v1")
app.include_router(fees_router, prefix="/api/v1")
