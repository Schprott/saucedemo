from dataclasses import dataclass


@dataclass
class CheckoutInfo:
    first_name: str
    last_name: str
    postal_code: str