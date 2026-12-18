from dataclasses import dataclass
from decimal import Decimal
from typing import Protocol


@dataclass(frozen=True)
class InquiryResult:
    bill_amount: Decimal
    response_payload: str


@dataclass(frozen=True)
class PaymentResult:
    outcome: str  # success, refused, or unknown
    response_code: str
    response_payload: str


class BillerGateway(Protocol):
    configured: bool

    async def inquire(self, *, biller_code: str, service_code: str, inputs: dict[str, str]) -> InquiryResult:
        """Ask the external biller for the current bill amount."""
        ...

    async def pay(
        self, *, biller_code: str, service_code: str, reference: str,
        amount: Decimal, inputs: dict[str, str]
    ) -> PaymentResult:
        """Send a bill payment and classify the response."""
        ...
