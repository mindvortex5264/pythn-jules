import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.main import app
from backend.database import Base, get_db
import os

SQLALCHEMY_DATABASE_URL = "sqlite:///./test_accounting.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

@pytest.fixture(scope="function")
def db_session():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def auth_headers(db_session):
    client.post("/auth/register", json={"username": "accountinguser", "email": "accounting@test.com", "password": "password"})
    login_response = client.post("/auth/token", data={"username": "accountinguser", "password": "password"})
    token = login_response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

@pytest.fixture(scope="function")
def setup_for_accounting(auth_headers):
    """Fixture to create a customer, category, and inventory item."""
    customer_res = client.post("/customers/", headers=auth_headers, json={"name": "Accounting Customer"})
    customer_id = customer_res.json()["id"]

    cat_res = client.post("/inventory/categories/", headers=auth_headers, json={"name": "Accounting Category"})
    category_id = cat_res.json()["id"]

    item_res = client.post(
        "/inventory/items/",
        headers=auth_headers,
        data={
            "name": "Accounting Item", "weight_grams": "1", "purchase_price": "10",
            "sell_price": "20", "stock_quantity": "100", "category_id": category_id
        }
    )
    item_id = item_res.json()["id"]

    return {"customer_id": customer_id, "item_id": item_id}


def test_invoice_creation_creates_accounting_entry(auth_headers, setup_for_accounting):
    """
    Test that creating an invoice automatically generates a corresponding
    'income' entry in the accounting ledger.
    """
    customer_id = setup_for_accounting["customer_id"]
    item_id = setup_for_accounting["item_id"]

    # Create an invoice
    invoice_data = {
        "customer_id": customer_id,
        "items": [{"inventory_item_id": item_id, "quantity": 3}]
    }
    invoice_response = client.post("/invoices/", headers=auth_headers, json=invoice_data)
    assert invoice_response.status_code == 200
    invoice_id = invoice_response.json()["id"]

    # Check the income ledger
    ledger_response = client.get("/accounting/ledger/income", headers=auth_headers)
    assert ledger_response.status_code == 200

    ledger_entries = ledger_response.json()
    assert len(ledger_entries) == 1

    income_entry = ledger_entries[0]
    assert income_entry["entry_type"] == "income"
    assert income_entry["category"] == "sales"
    assert income_entry["amount"] == 20 * 3 # sell_price * quantity
    assert income_entry["reference_id"] == invoice_id
    assert income_entry["reference_type"] == "invoice"
