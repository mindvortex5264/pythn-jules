from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend import crud, schemas, auth
from backend.database import get_db

router = APIRouter(
    prefix="/settings",
    tags=["Settings"],
    dependencies=[Depends(auth.get_current_active_user)]
)

@router.get("/", response_model=schemas.CompanySetting)
def read_settings(db: Session = Depends(get_db)):
    """
    Retrieve the company settings.
    """
    return crud.get_settings(db)

@router.put("/", response_model=schemas.CompanySetting)
def update_settings(settings_data: schemas.CompanySettingCreate, db: Session = Depends(get_db)):
    """
    Update the company settings.
    """
    return crud.update_settings(db, settings_data=settings_data)
