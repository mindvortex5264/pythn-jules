import pytest
from datetime import date, timedelta

@pytest.fixture(scope="function")
def setup_invoices(auth_client):
    """Fixture to create data for report tests."""
    customer_res = auth_client.post("/customers/", json={"name": "Report Customer"})
    customer_id = customer_res.json()["id"]

    cat_res = auth_client.post("/inventory/categories/", json={"name": "Report Category"})
    category_id = cat_res.json()["id"]

    item_res = auth_client.post(
        "/inventory/items/",
        data={"name": "Report Item", "weight_grams": "1", "purchase_price": "10", "sell_price": "20", "stock_quantity": "100", "category_id": category_id}
    )
    item_id = item_res.json()["id"]

    today = date.today()
    yesterday = today - timedelta(days=1)
    day_before = today - timedelta(days=2)

    # Invoice 1 (Yesterday): 2 items = 40
    auth_client.post("/invoices/", json={
        "customer_id": customer_id, "items": [{"inventory_item_id": item_id, "quantity": 2}],
        "created_at": yesterday.isoformat() + "T12:00:00"
    })
    # Invoice 2 (Yesterday): 3 items = 60
    auth_client.post("/invoices/", json={
        "customer_id": customer_id, "items": [{"inventory_item_id": item_id, "quantity": 3}],
        "created_at": yesterday.isoformat() + "T13:00:00"
    })
    # Invoice 3 (Day Before): 5 items = 100
    auth_client.post("/invoices/", json={
        "customer_id": customer_id, "items": [{"inventory_item_id": item_id, "quantity": 5}],
        "created_at": day_before.isoformat() + "T14:00:00"
    })

    return {"today": today, "yesterday": yesterday, "day_before": day_before}

def test_get_sales_trend(auth_client, setup_invoices):
    """Test the sales trend report endpoint."""
    start_date = setup_invoices["day_before"]
    end_date = setup_invoices["today"]

    response = auth_client.get(
        f"/reports/sales-trend?start_date={start_date.isoformat()}&end_date={end_date.isoformat()}"
    )
    assert response.status_code == 200
    data = response.json()

    assert len(data) == 2

    day_before_data = next((item for item in data if item["date"] == setup_invoices["day_before"].isoformat()), None)
    assert day_before_data is not None
    assert day_before_data["total_sales"] == 100

    yesterday_data = next((item for item in data if item["date"] == setup_invoices["yesterday"].isoformat()), None)
    assert yesterday_data is not None
    assert yesterday_data["total_sales"] == 100

def test_get_dashboard_summary(auth_client, setup_invoices):
    """Test the dashboard summary endpoint."""
    response = auth_client.get("/reports/dashboard-summary")
    assert response.status_code == 200
    data = response.json()

    assert data["total_sales"] == 200
    assert data["total_inventory_value"] == 900
    assert data["total_customer_debt"] == 200
    assert data["low_stock_item_count"] == 0
