from sqlalchemy.orm import Session
from . import models, schemas
from uuid import UUID

# Category CRUD
def get_category(db: Session, category_id: UUID):
    return db.query(models.Category).filter(models.Category.id == category_id).first()

def get_categories(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Category).offset(skip).limit(limit).all()

def create_category(db: Session, category: schemas.CategoryCreate):
    db_category = models.Category(**category.model_dump())
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

def update_category(db: Session, category_id: UUID, category: schemas.CategoryCreate):
    db_category = get_category(db, category_id=category_id)
    if db_category:
        update_data = category.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_category, key, value)
        db.commit()
        db.refresh(db_category)
    return db_category

def delete_category(db: Session, category_id: UUID):
    db_category = get_category(db, category_id=category_id)
    if db_category:
        db.delete(db_category)
        db.commit()
    return db_category

# Inventory Item CRUD
def get_inventory_item(db: Session, item_id: UUID):
    return db.query(models.InventoryItem).filter(models.InventoryItem.id == item_id).first()

def get_inventory_items(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.InventoryItem).offset(skip).limit(limit).all()

def create_inventory_item(db: Session, item: schemas.InventoryItemCreate, image_url: str = None):
    db_item = models.InventoryItem(**item.model_dump(), image_url=image_url)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def update_inventory_item(db: Session, item_id: UUID, item: schemas.InventoryItemCreate):
    db_item = get_inventory_item(db, item_id=item_id)
    if db_item:
        update_data = item.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_item, key, value)
        db.commit()
        db.refresh(db_item)
    return db_item

def delete_inventory_item(db: Session, item_id: UUID):
    db_item = get_inventory_item(db, item_id=item_id)
    if db_item:
        db.delete(db_item)
        db.commit()
    return db_item

# Customer CRUD
def get_customer(db: Session, customer_id: UUID):
    return db.query(models.Customer).filter(models.Customer.id == customer_id).first()

def get_customers(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Customer).offset(skip).limit(limit).all()

def create_customer(db: Session, customer: schemas.CustomerCreate):
    db_customer = models.Customer(**customer.model_dump())
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer

def update_customer(db: Session, customer_id: UUID, customer: schemas.CustomerCreate):
    db_customer = get_customer(db, customer_id=customer_id)
    if db_customer:
        update_data = customer.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_customer, key, value)
        db.commit()
        db.refresh(db_customer)
    return db_customer

import datetime
from sqlalchemy.exc import IntegrityError

def delete_customer(db: Session, customer_id: UUID):
    db_customer = get_customer(db, customer_id=customer_id)
    if db_customer:
        db.delete(db_customer)
        db.commit()
    return db_customer

# Accounting CRUD
def get_entries_by_type(db: Session, entry_type: str, skip: int = 0, limit: int = 100):
    return db.query(models.AccountingEntry).filter(models.AccountingEntry.entry_type == entry_type).offset(skip).limit(limit).all()

from sqlalchemy import func

def create_accounting_entry(db: Session, entry: schemas.AccountingEntryCreate):
    db_entry = models.AccountingEntry(**entry.model_dump())
    db.add(db_entry)
    # This function assumes it's called within a larger transaction, so no commit here.
    return db_entry

# Analytics Functions
def get_total_sales(db: Session):
    return db.query(func.sum(models.Invoice.total_amount)).scalar() or 0

def get_total_inventory_value(db: Session):
    return db.query(func.sum(models.InventoryItem.purchase_price * models.InventoryItem.stock_quantity)).scalar() or 0

def get_total_customer_debt(db: Session):
    return db.query(func.sum(models.Customer.current_debt)).scalar() or 0

def get_low_stock_item_count(db: Session):
    return db.query(func.count(models.InventoryItem.id)).filter(models.InventoryItem.stock_quantity < models.InventoryItem.min_stock_level).scalar() or 0

def get_sales_trend(db: Session, start_date: datetime.date, end_date: datetime.date):
    return (
        db.query(
            func.date(models.Invoice.created_at).label("date"),
            func.sum(models.Invoice.total_amount).label("total_sales"),
        )
        .filter(func.date(models.Invoice.created_at) >= start_date)
        .filter(func.date(models.Invoice.created_at) <= end_date)
        .group_by(func.date(models.Invoice.created_at))
        .order_by(func.date(models.Invoice.created_at))
        .all()
    )

# Invoice CRUD
def get_invoice(db: Session, invoice_id: UUID):
    return db.query(models.Invoice).filter(models.Invoice.id == invoice_id).first()

def get_invoices(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Invoice).order_by(models.Invoice.created_at.desc()).offset(skip).limit(limit).all()

def create_invoice(db: Session, invoice: schemas.InvoiceCreate):
    db.begin_nested() # Use a nested transaction or savepoint
    try:
        # 1. Fetch customer
        db_customer = get_customer(db, customer_id=invoice.customer_id)
        if not db_customer:
            raise ValueError("Customer not found")

        # 2. Process items and calculate total
        total_amount = 0
        invoice_items_to_create = []
        for item_in in invoice.items:
            db_inventory_item = get_inventory_item(db, item_id=item_in.inventory_item_id)
            if not db_inventory_item:
                raise ValueError(f"Inventory item with id {item_in.inventory_item_id} not found")
            if db_inventory_item.stock_quantity < item_in.quantity:
                raise ValueError(f"Insufficient stock for item: {db_inventory_item.name}")

            # Decrement stock
            db_inventory_item.stock_quantity -= item_in.quantity

            item_total_price = db_inventory_item.sell_price * item_in.quantity
            total_amount += item_total_price

            invoice_items_to_create.append(models.InvoiceItem(
                inventory_item_id=item_in.inventory_item_id,
                quantity=item_in.quantity,
                unit_price=db_inventory_item.sell_price,
                total_price=item_total_price,
                weight_grams=db_inventory_item.weight_grams * item_in.quantity
            ))

        # 3. Create Invoice record
        invoice_number = f"INV-{datetime.datetime.now().strftime('%Y%m%d%H%M%S%f')}"
        remaining_amount = total_amount - invoice.paid_amount

        db_invoice = models.Invoice(
            invoice_number=invoice_number,
            customer_id=invoice.customer_id,
            total_amount=total_amount,
            paid_amount=invoice.paid_amount,
            remaining_amount=remaining_amount,
            status=invoice.status,
            # This is a placeholder for a more complex gram-based calculation
            gold_price_per_gram=0,
            created_at=invoice.created_at if invoice.created_at else datetime.datetime.now()
        )

        # 4. Update customer records
        db_customer.total_purchases = (db_customer.total_purchases or 0) + total_amount
        db_customer.current_debt = (db_customer.current_debt or 0) + remaining_amount
        db_customer.last_purchase_date = datetime.datetime.now()

        # 5. Add invoice to session and flush to get the ID
        db.add(db_invoice)
        db_invoice.items = invoice_items_to_create
        db.flush()

        # 6. Create Accounting Entry for the income, now with the invoice ID
        create_accounting_entry(db, entry=schemas.AccountingEntryCreate(
            entry_type='income',
            category='sales',
            amount=total_amount,
            description=f"Invoice {invoice_number} for customer {db_customer.name}",
            reference_id=db_invoice.id,
            reference_type='invoice'
        ))

        # 7. Commit the entire transaction
        db.commit()
        db.refresh(db_invoice)
        return db_invoice

    except (ValueError, IntegrityError) as e:
        db.rollback()
        raise e

# Settings CRUD
def get_settings(db: Session):
    settings = db.query(models.CompanySetting).first()
    if not settings:
        settings = models.CompanySetting()
        db.add(settings)
        db.commit()
        db.refresh(settings)
    return settings

def update_settings(db: Session, settings_data: schemas.CompanySettingCreate):
    settings = get_settings(db)
    update_data = settings_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(settings, key, value)
    db.commit()
    db.refresh(settings)
    return settings
