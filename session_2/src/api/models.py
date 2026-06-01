from pydantic import BaseModel
from typing import Any

class PaymentRequest(BaseModel):
    user: str
    items: list[dict]
    payment_method: str
    payment_payload: dict