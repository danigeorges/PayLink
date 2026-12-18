import json
from decimal import Decimal, InvalidOperation

from paylink.core.errors import IntegrationUnavailableError, ValidationError
from paylink.modules.biller_integration.ports import InquiryResult, PaymentResult


class MockBillerGateway:
    """Local-only adapter; simulates a provider but is not a real biller API."""

    configured = True

    async def inquire(self, *, biller_code: str, service_code: str, inputs: dict[str, str]) -> InquiryResult:
        raw_amount = inputs.get("mock_bill_amount")
        if raw_amount is None:
            raise ValidationError(
                "The development mock expects an input named 'mock_bill_amount'. "
                "A real provider adapter must obtain the amount from the biller."
            )
        try:
            amount = Decimal(raw_amount)
        except InvalidOperation as exc:
            raise ValidationError("mock_bill_amount must be a decimal number") from exc
        if not amount.is_finite() or amount <= 0:
            raise ValidationError("mock_bill_amount must be a finite number greater than zero")
        return InquiryResult(
            bill_amount=amount,
            response_payload=json.dumps({
                "mock": True, "biller": biller_code, "service": service_code,
            }),
        )

    async def pay(
        self, *, biller_code: str, service_code: str, reference: str,
        amount: Decimal, inputs: dict[str, str]
    ) -> PaymentResult:
        # This local adapter returns a synthetic success only. Refusal/timeout cases
        # should be tested by injecting a test gateway implementing BillerGateway.
        return PaymentResult(
            outcome="success",
            response_code="MOCK-00",
            response_payload=json.dumps({
                "mock": True,
                "biller": biller_code,
                "service": service_code,
                "reference": reference,
                "amount": str(amount),
            }),
        )


class UnconfiguredBillerGateway:
    """Safe fallback when no real biller provider has been configured."""

    configured = False

    async def inquire(self, **kwargs) -> InquiryResult:
        raise IntegrationUnavailableError("No real biller adapter has been configured")

    async def pay(self, **kwargs) -> PaymentResult:
        raise IntegrationUnavailableError("No real biller adapter has been configured")
