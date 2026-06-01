
from typing import Callable
from payments.adapter import PaymentBaseAdapter
from payments.providers import MBWayPayment, PaypalPayment

class PaymentProviderFactory:
    REGISTRY:dict[str, Callable] = {
        "mbway": MBWayPayment,
        "paypal": PaypalPayment
    }

    def get_provider(self, name:str)->PaymentBaseAdapter:
        provider = self.REGISTRY.get(name, None)

        if not provider:
            raise ValueError(f"Unsupported payment provider '{name}'. Supported: {', '.join(self.REGISTRY.keys())}")

        return provider()