from pydantic import BaseModel, EmailStr
from typing import Optional, List
from uuid import UUID
from datetime import datetime, date

class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class User(UserBase):
    id: UUID
    is_active: bool
    role_id: Optional[UUID] = None

    class Config:
        from_attributes = True


# Schemas for Reports

class SalesTrendPoint(BaseModel):
    date: date
    total_sales: float

class DashboardStats(BaseModel):
    total_sales: float
    total_inventory_value: float
    total_customer_debt: float
    low_stock_item_count: int


# Schemas for Settings

class CompanySettingBase(BaseModel):
    company_name: Optional[str] = None
    company_logo_url: Optional[str] = None
    company_address: Optional[str] = None
    default_gold_price: Optional[float] = None
    default_labor_percentage: Optional[float] = None
    default_profit_percentage: Optional[float] = None
    default_vat_percentage: Optional[float] = None

class CompanySettingCreate(CompanySettingBase):
    pass

class CompanySetting(CompanySettingBase):
    id: UUID

    class Config:
        from_attributes = True


# Schemas for Accounting

class AccountingEntryBase(BaseModel):
    entry_type: str
    category: str
    amount: Optional[float] = None
    weight_grams: Optional[float] = None
    description: str
    reference_id: Optional[UUID] = None
    reference_type: Optional[str] = None
    transaction_date: Optional[datetime] = None

class AccountingEntryCreate(AccountingEntryBase):
    pass

class AccountingEntry(AccountingEntryBase):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True

class TokenData(BaseModel):
    username: Optional[str] = None

class Token(BaseModel):
    access_token: str
    token_type: str


# Schemas for Inventory Management

class CategoryBase(BaseModel):
    name: str
    description: Optional[str] = None
    parent_id: Optional[UUID] = None

class CategoryCreate(CategoryBase):
    pass

class Category(CategoryBase):
    id: UUID

    class Config:
        from_attributes = True

class InventoryItemBase(BaseModel):
    name: str
    description: Optional[str] = None
    weight_grams: float
    purchase_price: float
    sell_price: float
    stock_quantity: int
    min_stock_level: Optional[int] = 5
    category_id: UUID

class InventoryItemCreate(InventoryItemBase):
    pass

class InventoryItem(InventoryItemBase):
    id: UUID
    is_active: bool
    image_url: Optional[str] = None

    class Config:
        from_attributes = True


# Schemas for Customer Management

class CustomerBase(BaseModel):
    name: str
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    address: Optional[str] = None

class CustomerCreate(CustomerBase):
    pass

class Customer(CustomerBase):
    id: UUID
    total_purchases: float = 0
    current_debt: float = 0
    last_purchase_date: Optional[datetime] = None

    class Config:
        from_attributes = True


# Schemas for Invoice Management

class InvoiceItemBase(BaseModel):
    inventory_item_id: UUID
    quantity: int

class InvoiceItemCreate(InvoiceItemBase):
    pass

class InvoiceItem(InvoiceItemBase):
    id: UUID
    unit_price: float
    total_price: float
    weight_grams: float

    class Config:
        from_attributes = True

class InvoiceBase(BaseModel):
    customer_id: UUID
    paid_amount: float = 0
    status: str = "pending"
    created_at: Optional[datetime] = None # For testing

class InvoiceCreate(InvoiceBase):
    items: List[InvoiceItemCreate]

class Invoice(InvoiceBase):
    id: UUID
    invoice_number: str
    total_amount: float
    remaining_amount: float
    created_at: datetime
    items: List[InvoiceItem] = []

    class Config:
        from_attributes = True
