import uuid
import asyncio
from src.api.models import PayRequest, PayResponse

SUPPORTED_METHODS = {"credit_card", "paypal", "crypto", "bank_transfer"}

async def simulate_payment(req: PayRequest) -> PayResponse:
    """Simulate a payment gateway call with a short artificial delay."""

    # Fakes a network round-trip
    await asyncio.sleep(0.3)

    if req.payment_method not in SUPPORTED_METHODS:
        return PayResponse(
            success=False,
            transaction_id="",
            message=f"Unsupported payment method '{req.payment_method}'. "
                    f"Supported: {', '.join(SUPPORTED_METHODS)}",
            total_charged=0.0,
        )

    total = sum(item.unit_price * item.quantity for item in req.cart)
    transaction_id = str(uuid.uuid4())

    return PayResponse(
        success=True,
        transaction_id=transaction_id,
        message=f"Payment of ${total:.2f} processed successfully via {req.payment_method}.",
        total_charged=round(total, 2),
    )