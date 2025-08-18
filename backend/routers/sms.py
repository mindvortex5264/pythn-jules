from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from uuid import UUID

from backend import crud, auth, sms
from backend.database import get_db

router = APIRouter(
    prefix="/sms",
    tags=["SMS"],
    dependencies=[Depends(auth.get_current_active_user)]
)

class SMSBody(BaseModel):
    customer_id: UUID
    message: str

@router.post("/send")
def send_customer_sms(sms_body: SMSBody, db: Session = Depends(get_db)):
    """
    Sends an SMS to a specific customer.
    """
    customer = crud.get_customer(db, customer_id=sms_body.customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    if not customer.phone:
        raise HTTPException(status_code=400, detail="Customer does not have a phone number.")

    sms_result = sms.send_sms(phone_number=customer.phone, message=sms_body.message)

    if sms_result.get("status") != "success":
        raise HTTPException(status_code=500, detail="Failed to send SMS.")

    return {"status": "success", "detail": "SMS sent successfully.", "gateway_response": sms_result}
