from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List, Optional
from uuid import UUID
import shutil
import uuid

from backend import crud, models, schemas, auth
from backend.database import get_db

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"],
    dependencies=[Depends(auth.get_current_active_user)]
)

@router.post("/categories/", response_model=schemas.Category)
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    return crud.create_category(db=db, category=category)

@router.get("/categories/", response_model=List[schemas.Category])
def read_categories(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    categories = crud.get_categories(db, skip=skip, limit=limit)
    return categories

@router.get("/categories/{category_id}", response_model=schemas.Category)
def read_category(category_id: UUID, db: Session = Depends(get_db)):
    db_category = crud.get_category(db, category_id=category_id)
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return db_category

@router.put("/categories/{category_id}", response_model=schemas.Category)
def update_category(category_id: UUID, category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    db_category = crud.update_category(db, category_id=category_id, category=category)
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return db_category

@router.delete("/categories/{category_id}", response_model=schemas.Category)
def delete_category(category_id: UUID, db: Session = Depends(get_db)):
    db_category = crud.delete_category(db, category_id=category_id)
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return db_category

@router.post("/items/", response_model=schemas.InventoryItem)
def create_inventory_item(
    db: Session = Depends(get_db),
    name: str = Form(...),
    description: Optional[str] = Form(None),
    weight_grams: float = Form(...),
    purchase_price: float = Form(...),
    sell_price: float = Form(...),
    stock_quantity: int = Form(...),
    min_stock_level: Optional[int] = Form(5),
    category_id: UUID = Form(...),
    file: Optional[UploadFile] = File(None)
):
    # Check if category exists
    category = crud.get_category(db, category_id=category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")

    image_url = None
    if file:
        # Sanitize filename to prevent directory traversal attacks
        safe_filename = str(uuid.uuid4()) + "_" + file.filename.lstrip('/')
        file_path = f"backend/uploads/inventory_images/{safe_filename}"

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        image_url = f"/uploads/inventory_images/{safe_filename}"

    item_data = schemas.InventoryItemCreate(
        name=name, description=description, weight_grams=weight_grams,
        purchase_price=purchase_price, sell_price=sell_price,
        stock_quantity=stock_quantity, min_stock_level=min_stock_level,
        category_id=category_id
    )

    return crud.create_inventory_item(db=db, item=item_data, image_url=image_url)

@router.get("/items/", response_model=List[schemas.InventoryItem])
def read_inventory_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    items = crud.get_inventory_items(db, skip=skip, limit=limit)
    return items

@router.get("/items/{item_id}", response_model=schemas.InventoryItem)
def read_inventory_item(item_id: UUID, db: Session = Depends(get_db)):
    db_item = crud.get_inventory_item(db, item_id=item_id)
    if db_item is None:
        raise HTTPException(status_code=404, detail="Inventory item not found")
    return db_item

@router.put("/items/{item_id}", response_model=schemas.InventoryItem)
def update_inventory_item(item_id: UUID, item: schemas.InventoryItemCreate, db: Session = Depends(get_db)):
    db_item = crud.update_inventory_item(db, item_id=item_id, item=item)
    if db_item is None:
        raise HTTPException(status_code=404, detail="Inventory item not found")
    return db_item

@router.delete("/items/{item_id}", response_model=schemas.InventoryItem)
def delete_inventory_item(item_id: UUID, db: Session = Depends(get_db)):
    db_item = crud.delete_inventory_item(db, item_id=item_id)
    if db_item is None:
        raise HTTPException(status_code=404, detail="Inventory item not found")
    return db_item
