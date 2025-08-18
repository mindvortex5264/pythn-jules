import pytest
from datetime import date, timedelta

@pytest.fixture(scope="function")
def setup_data(auth_client):
    """Fixture to create a customer, category, and inventory item for invoice tests."""
    customer_res = auth_client.post("/customers/", json={"name": "Test Customer"})
    customer_id = customer_res.json()["id"]

    cat_res = auth_client.post("/inventory/categories/", json={"name": "Invoice Test Category"})
    category_id = cat_res.json()["id"]

    item_res = auth_client.post(
        "/inventory/items/",
        data={
            "name": "Test Item for Invoice", "weight_grams": "10", "purchase_price": "10",
            "sell_price": "150", "stock_quantity": "20", "category_id": category_id
        }
    )
    item_id = item_res.json()["id"]

    return {"customer_id": customer_id, "item_id": item_id, "initial_stock": 20}


def test_create_invoice_success(auth_client, setup_data):
    """Test successful creation of an invoice and its side-effects."""
    customer_id = setup_data["customer_id"]
    item_id = setup_data["item_id"]

    invoice_data = {
        "customer_id": customer_id,
        "items": [{"inventory_item_id": item_id, "quantity": 5}]
    }

    response = auth_client.post("/invoices/", json=invoice_data)
    assert response.status_code == 200, response.json()

    invoice = response.json()
    assert invoice["customer_id"] == customer_id
    assert invoice["total_amount"] == 150 * 5

    item_res = auth_client.get(f"/inventory/items/{item_id}")
    assert item_res.json()["stock_quantity"] == setup_data["initial_stock"] - 5

    customer_res = auth_client.get(f"/customers/{customer_id}")
    assert customer_res.json()["current_debt"] == 150 * 5

def test_create_invoice_insufficient_stock(auth_client, setup_data):
    """Test creating an invoice fails if stock is insufficient."""
    customer_id = setup_data["customer_id"]
    item_id = setup_data["item_id"]

    invoice_data = {
        "customer_id": customer_id,
        "items": [{"inventory_item_id": item_id, "quantity": 99}]
    }

    response = auth_client.post("/invoices/", json=invoice_data)
    assert response.status_code == 400
    assert "Insufficient stock" in response.json()["detail"]
