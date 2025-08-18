def test_create_customer(auth_client):
    """Test creating a customer."""
    response = auth_client.post(
        "/customers/",
        json={"name": "John Doe", "email": "john.doe@example.com", "phone": "1234567890"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "John Doe"
    assert data["email"] == "john.doe@example.com"
    assert "id" in data

def test_read_customers(auth_client):
    """Test reading a list of customers."""
    auth_client.post("/customers/", json={"name": "Jane Doe"})
    response = auth_client.get("/customers/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 1
    assert data[0]["name"] == "Jane Doe"

def test_update_customer(auth_client):
    """Test updating a customer's phone number."""
    create_response = auth_client.post("/customers/", json={"name": "Update Me"})
    customer_id = create_response.json()["id"]

    update_response = auth_client.put(
        f"/customers/{customer_id}",
        json={"name": "Update Me", "phone": "9876543210"},
    )
    assert update_response.status_code == 200
    assert update_response.json()["phone"] == "9876543210"

def test_delete_customer(auth_client):
    """Test deleting a customer."""
    create_response = auth_client.post("/customers/", json={"name": "Delete Me"})
    customer_id = create_response.json()["id"]

    delete_response = auth_client.delete(f"/customers/{customer_id}")
    assert delete_response.status_code == 200

    get_response = auth_client.get(f"/customers/{customer_id}")
    assert get_response.status_code == 404
