from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from datetime import date

from backend import crud, schemas, auth
from backend.database import get_db

router = APIRouter(
    prefix="/reports",
    tags=["Reports"],
    dependencies=[Depends(auth.get_current_active_user)]
)

@router.get("/sales-trend", response_model=List[schemas.SalesTrendPoint])
def read_sales_trend(start_date: date, end_date: date, db: Session = Depends(get_db)):
    """
    Reads sales trend data within a given date range.
    """
    return crud.get_sales_trend(db, start_date=start_date, end_date=end_date)

@router.get("/dashboard-summary", response_model=schemas.DashboardStats)
def get_dashboard_summary(db: Session = Depends(get_db)):
    """
    Retrieves a summary of key statistics for the dashboard.
    """
    total_sales = crud.get_total_sales(db)
    total_inventory_value = crud.get_total_inventory_value(db)
    total_customer_debt = crud.get_total_customer_debt(db)
    low_stock_item_count = crud.get_low_stock_item_count(db)

    return schemas.DashboardStats(
        total_sales=total_sales,
        total_inventory_value=total_inventory_value,
        total_customer_debt=total_customer_debt,
        low_stock_item_count=low_stock_item_count,
    )
