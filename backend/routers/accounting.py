from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from backend import crud, schemas, auth
from backend.database import get_db

router = APIRouter(
    prefix="/accounting",
    tags=["Accounting"],
    dependencies=[Depends(auth.get_current_active_user)]
)

@router.get("/ledger/{entry_type}", response_model=List[schemas.AccountingEntry])
def read_ledger(entry_type: str, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Reads ledger entries for a given type (e.g., 'income', 'expense').
    """
    entries = crud.get_entries_by_type(db, entry_type=entry_type, skip=skip, limit=limit)
    return entries
