import uuid
from sqlalchemy import (
    Column, String, Boolean, DateTime, DECIMAL, Integer, Text, ForeignKey, func
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import JSON
from sqlalchemy.orm import relationship
from backend.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    role_id = Column(UUID(as_uuid=True), ForeignKey("roles.id"), index=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    role = relationship("Role", back_populates="users")

class Role(Base):
    __tablename__ = "roles"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(50), unique=True, nullable=False, index=True)
    description = Column(Text)
    permissions = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=func.now())
    users = relationship("User", back_populates="role")

class Category(Base):
    __tablename__ = "categories"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False, index=True)
    parent_id = Column(UUID(as_uuid=True), ForeignKey("categories.id"), index=True)
    description = Column(Text)
    created_at = Column(DateTime, default=func.now())
    parent = relationship("Category", remote_side=[id], back_populates="children")
    children = relationship("Category", back_populates="parent")
    inventory_items = relationship("InventoryItem", back_populates="category")

class InventoryItem(Base):
    __tablename__ = "inventory_items"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(200), nullable=False, index=True)
    category_id = Column(UUID(as_uuid=True), ForeignKey("categories.id"), index=True)
    weight_grams = Column(DECIMAL(10, 3), nullable=False)
    purchase_price = Column(DECIMAL(12, 2), nullable=False)
    sell_price = Column(DECIMAL(12, 2), nullable=False)
    stock_quantity = Column(Integer, nullable=False, default=0)
    min_stock_level = Column(Integer, default=5)
    description = Column(Text)
    image_url = Column(String(500))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    category = relationship("Category", back_populates="inventory_items")
    invoice_items = relationship("InvoiceItem", back_populates="inventory_item")

class Customer(Base):
    __tablename__ = "customers"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(200), nullable=False, index=True)
    phone = Column(String(20), index=True)
    email = Column(String(100), index=True)
    address = Column(Text)
    total_purchases = Column(DECIMAL(12, 2), default=0)
    current_debt = Column(DECIMAL(12, 2), default=0, index=True)
    last_purchase_date = Column(DateTime)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    invoices = relationship("Invoice", back_populates="customer")

class Invoice(Base):
    __tablename__ = "invoices"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    invoice_number = Column(String(50), unique=True, nullable=False, index=True)
    customer_id = Column(UUID(as_uuid=True), ForeignKey("customers.id"), index=True)
    total_amount = Column(DECIMAL(12, 2), nullable=False)
    paid_amount = Column(DECIMAL(12, 2), default=0)
    remaining_amount = Column(DECIMAL(12, 2), nullable=False)
    gold_price_per_gram = Column(DECIMAL(10, 2), nullable=False)
    labor_cost_percentage = Column(DECIMAL(5, 2), default=0)
    profit_percentage = Column(DECIMAL(5, 2), default=0)
    vat_percentage = Column(DECIMAL(5, 2), default=0)
    status = Column(String(20), default="pending", index=True)
    created_at = Column(DateTime, default=func.now(), index=True)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    customer = relationship("Customer", back_populates="invoices")
    items = relationship("InvoiceItem", back_populates="invoice", cascade="all, delete-orphan")

class InvoiceItem(Base):
    __tablename__ = "invoice_items"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    invoice_id = Column(UUID(as_uuid=True), ForeignKey("invoices.id"), nullable=False, index=True)
    inventory_item_id = Column(UUID(as_uuid=True), ForeignKey("inventory_items.id"), nullable=False, index=True)
    quantity = Column(Integer, nullable=False)
    unit_price = Column(DECIMAL(12, 2), nullable=False)
    total_price = Column(DECIMAL(12, 2), nullable=False)
    weight_grams = Column(DECIMAL(10, 3), nullable=False)
    invoice = relationship("Invoice", back_populates="items")
    inventory_item = relationship("InventoryItem", back_populates="invoice_items")

class AccountingEntry(Base):
    __tablename__ = "accounting_entries"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    entry_type = Column(String(20), nullable=False, index=True)
    category = Column(String(50), nullable=False, index=True)
    amount = Column(DECIMAL(12, 2))
    weight_grams = Column(DECIMAL(10, 3))
    description = Column(Text, nullable=False)
    reference_id = Column(UUID(as_uuid=True), index=True)
    reference_type = Column(String(50))
    transaction_date = Column(DateTime, default=func.now(), index=True)
    created_at = Column(DateTime, default=func.now())

class CompanySetting(Base):
    __tablename__ = "company_settings"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    company_name = Column(String(200))
    company_logo_url = Column(String(500))
    company_address = Column(Text)
    default_gold_price = Column(DECIMAL(10, 2))
    default_labor_percentage = Column(DECIMAL(5, 2))
    default_profit_percentage = Column(DECIMAL(5, 2))
    default_vat_percentage = Column(DECIMAL(5, 2))
    invoice_template = Column(JSON)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
