import io
import os

def test_create_category(auth_client):
    """Test creating a category."""
    response = auth_client.post(
        "/inventory/categories/",
        json={"name": "Gold Rings", "description": "18k gold rings"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Gold Rings"
    assert "id" in data

def test_read_categories(auth_client):
    """Test reading a list of categories."""
    auth_client.post("/inventory/categories/", json={"name": "Test Category"})
    response = auth_client.get("/inventory/categories/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["name"] == "Test Category"

def test_create_inventory_item(auth_client):
    """Test creating an inventory item."""
    cat_response = auth_client.post("/inventory/categories/", json={"name": "Necklaces"})
    category_id = cat_response.json()["id"]
    item_response = auth_client.post(
        "/inventory/items/",
        data={
            "name": "Gold Chain", "weight_grams": "10.5", "purchase_price": "500.0",
            "sell_price": "750.0", "stock_quantity": "5", "category_id": str(category_id),
        },
    )
    assert item_response.status_code == 200
    data = item_response.json()
    assert data["name"] == "Gold Chain"
    assert data["category_id"] == category_id

def test_create_item_invalid_category(auth_client):
    """Test creating an item with a non-existent category fails."""
    invalid_category_id = "a1b2c3d4-e5f6-a1b2-c3d4-e5f6a1b2c3d4"
    item_response = auth_client.post(
        "/inventory/items/",
        data={
            "name": "Phantom Item", "weight_grams": "1.0", "purchase_price": "10.0",
            "sell_price": "20.0", "stock_quantity": "1", "category_id": invalid_category_id,
        },
    )
    assert item_response.status_code == 404

def test_update_category(auth_client):
    """Test updating a category's name."""
    cat_response = auth_client.post("/inventory/categories/", json={"name": "Old Name"})
    category_id = cat_response.json()["id"]
    update_response = auth_client.put(f"/inventory/categories/{category_id}", json={"name": "New Name"})
    assert update_response.status_code == 200
    get_response = auth_client.get(f"/inventory/categories/{category_id}")
    assert get_response.json()["name"] == "New Name"

def test_delete_category(auth_client):
    """Test deleting a category."""
    cat_response = auth_client.post("/inventory/categories/", json={"name": "To Be Deleted"})
    category_id = cat_response.json()["id"]
    delete_response = auth_client.delete(f"/inventory/categories/{category_id}")
    assert delete_response.status_code == 200
    get_response = auth_client.get(f"/inventory/categories/{category_id}")
    assert get_response.status_code == 404

def test_update_inventory_item(auth_client):
    """Test updating an inventory item's price."""
    cat_response = auth_client.post("/inventory/categories/", json={"name": "Update Category"})
    category_id = cat_response.json()["id"]
    item_data = {
        "name": "Update Item", "weight_grams": "1.0", "purchase_price": "10.0",
        "sell_price": "20.0", "stock_quantity": "1", "category_id": str(category_id)
    }
    item_response = auth_client.post("/inventory/items/", data=item_data)
    item_id = item_response.json()["id"]
    put_data = {
        "name": "Update Item", "weight_grams": 1.0, "purchase_price": 10.0,
        "sell_price": 25.0, "stock_quantity": 1, "category_id": str(category_id)
    }
    update_response = auth_client.put(f"/inventory/items/{item_id}", json=put_data)
    assert update_response.status_code == 200
    assert update_response.json()["sell_price"] == 25.0

def test_delete_inventory_item(auth_client):
    """Test deleting an inventory item."""
    cat_resp = auth_client.post("/inventory/categories/", json={"name": "CategoryForDeleteTest"})
    cat_id = cat_resp.json()["id"]
    item_resp = auth_client.post(
        "/inventory/items/",
        data={
            "name": "Item to Delete", "weight_grams": "1", "purchase_price": "1",
            "sell_price": "1", "stock_quantity": "1", "category_id": cat_id
        }
    )
    item_id = item_resp.json()["id"]
    delete_response = auth_client.delete(f"/inventory/items/{item_id}")
    assert delete_response.status_code == 200
    get_response = auth_client.get(f"/inventory/items/{item_id}")
    assert get_response.status_code == 404

def test_create_inventory_item_with_image(auth_client):
    """Test creating an inventory item with an image upload."""
    cat_response = auth_client.post("/inventory/categories/", json={"name": "Image Test Category"})
    category_id = cat_response.json()["id"]
    item_data = {
        "name": "Item With Image", "weight_grams": "5.0", "purchase_price": "100",
        "sell_price": "150", "stock_quantity": "10", "category_id": str(category_id)
    }
    dummy_file_content = b"this is a test image"
    files = {"file": ("test_image.jpg", io.BytesIO(dummy_file_content), "image/jpeg")}
    response = auth_client.post("/inventory/items/", data=item_data, files=files)
    assert response.status_code == 200
    data = response.json()
    assert data["image_url"] is not None
    image_path = "backend" + data["image_url"]
    assert os.path.exists(image_path)
    with open(image_path, "rb") as f:
        assert f.read() == dummy_file_content
