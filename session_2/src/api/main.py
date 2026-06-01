from fastapi import FastAPI
from payments.factory import PaymentProviderFactory
from payments.adapter import PaymentBaseAdapter
from models import PaymentRequest

app = FastAPI(title="Payment API", version="1.0.0")

@app.post("/pay", response_model=PayResponse)
async def pay(payload:PaymentRequest):
   provider : PaymentBaseAdapter = PaymentProviderFactory().get_provider(name=payload.payment_method)
   await provider.pay(payload=payload.payment_payload)

   return 1