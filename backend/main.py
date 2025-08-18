from fastapi import FastAPI, Depends, Request
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from sqlalchemy import text

from backend import models, schemas, auth
from backend.database import get_db
from backend.routers import auth as auth_router
from backend.routers import inventory as inventory_router
from backend.routers import customers as customers_router
from backend.routers import invoices as invoices_router
from backend.routers import accounting as accounting_router
from backend.routers import reports as reports_router
from backend.routers import settings as settings_router
from backend.routers import sms as sms_router

app = FastAPI(title="Gold Shop API")

# Global Exception Handler
@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"message": f"An unexpected error occurred: {exc}"},
    )

# Include routers
app.include_router(auth_router.router, prefix="/auth")
app.include_router(inventory_router.router)
app.include_router(customers_router.router)
app.include_router(invoices_router.router)
app.include_router(accounting_router.router)
app.include_router(reports_router.router)
app.include_router(settings_router.router)
app.include_router(sms_router.router)


@app.get("/")
def read_root():
    """Root endpoint for the API."""
    return {"message": "Welcome to the Gold Shop API"}


@app.get("/users/me", response_model=schemas.User)
async def read_users_me(current_user: models.User = Depends(auth.get_current_active_user)):
    """Fetches the current authenticated user."""
    return current_user


@app.get("/health/db")
def db_health_check(db: Session = Depends(get_db)):
    """Checks the health of the database connection."""
    try:
        db.execute(text("SELECT 1"))
        return {"status": "ok", "message": "Database connection is healthy."}
    except Exception as e:
        return {"status": "error", "message": f"Database connection failed: {str(e)}"}
