from adapter import PaymentBaseAdapter

class MBWayPayment(PaymentBaseAdapter):
    async def pay(self, payload: dict) -> bool:
        # Simulates MBWay payment processing logic
        print(f"Processing MBWay payment with payload: {payload}")
        return True  # Simulates a successful payment
    
class PaypalPayment(PaymentBaseAdapter):
    async def pay(self, payload: dict) -> bool:
        print(f"Processing PayPal payment with payload: {payload}")
        return True