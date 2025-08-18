import os
from dotenv import load_dotenv

load_dotenv()

SMS_GATEWAY_URL = os.getenv("SMS_GATEWAY_URL")
SMS_API_KEY = os.getenv("SMS_API_KEY")
SMS_SENDER_ID = os.getenv("SMS_SENDER_ID")

def send_sms(phone_number: str, message: str):
    """
    Mock function to send an SMS.
    In a real application, this would make an HTTP request to an SMS gateway.
    """
    print(f"--- MOCK SMS ---")
    print(f"To: {phone_number}")
    print(f"From: {SMS_SENDER_ID}")
    print(f"Message: {message}")
    print(f"Gateway: {SMS_GATEWAY_URL}")
    print(f"--- END MOCK SMS ---")
    # In a real scenario, you would handle the response from the gateway.
    # For this mock, we'll always assume success.
    return {"status": "success", "message_id": "mock_sms_12345"}
