from unittest.mock import patch

@patch('backend.sms.send_sms')
def test_send_sms_success(mock_send_sms, auth_client):
    """Test successfully calling the send SMS endpoint."""
    mock_send_sms.return_value = {"status": "success", "message_id": "mock_sms_id"}

    customer_res = auth_client.post(
        "/customers/",
        json={"name": "SMS Test Customer", "phone": "1234567890"},
    )
    customer_id = customer_res.json()["id"]

    sms_data = {
        "customer_id": customer_id,
        "message": "Hello from the test suite!"
    }

    response = auth_client.post("/sms/send", json=sms_data)

    assert response.status_code == 200
    assert response.json()["status"] == "success"

    mock_send_sms.assert_called_once_with(
        phone_number="1234567890",
        message="Hello from the test suite!"
    )

def test_send_sms_customer_not_found(auth_client):
    """Test sending SMS to a non-existent customer."""
    non_existent_customer_id = "a1b2c3d4-e5f6-a1b2-c3d4-e5f6a1b2c3d4"
    sms_data = {
        "customer_id": non_existent_customer_id,
        "message": "This should fail."
    }
    response = auth_client.post("/sms/send", json=sms_data)
    assert response.status_code == 404
    assert response.json()["detail"] == "Customer not found"
