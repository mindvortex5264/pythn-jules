def test_get_initial_settings(auth_client):
    """Test retrieving initial default settings."""
    response = auth_client.get("/settings/")
    assert response.status_code == 200
    data = response.json()
    assert data["company_name"] is None
    assert data["default_gold_price"] is None

def test_update_settings(auth_client):
    """Test updating the company settings."""
    get_response = auth_client.get("/settings/")
    assert get_response.status_code == 200

    settings_data = {
        "company_name": "My Gold Shop",
        "default_profit_percentage": 15.5
    }

    update_response = auth_client.put("/settings/", json=settings_data)
    assert update_response.status_code == 200
    updated_data = update_response.json()
    assert updated_data["company_name"] == "My Gold Shop"
    assert updated_data["default_profit_percentage"] == 15.5

    get_again_response = auth_client.get("/settings/")
    assert get_again_response.status_code == 200
    persisted_data = get_again_response.json()
    assert persisted_data["company_name"] == "My Gold Shop"
    assert persisted_data["default_profit_percentage"] == 15.5
