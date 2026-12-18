from decimal import Decimal

import pytest

from paylink.core.errors import IntegrationUnavailableError, ValidationError
from paylink.modules.biller_integration.adapters.mock import (
    MockBillerGateway,
    UnconfiguredBillerGateway,
)
from paylink.modules.biller_integration.ports import InquiryResult, PaymentResult
from paylink.modules.biller_integration.registry import BillerGatewayFactory


def test_factory_creates_mock_gateway_case_insensitively():
    gateway = BillerGatewayFactory.create(" MOCK ")

    assert isinstance(gateway, MockBillerGateway)
    assert gateway.configured is True


def test_factory_uses_safe_fallback_for_unknown_mode():
    gateway = BillerGatewayFactory.create("production")

    assert isinstance(gateway, UnconfiguredBillerGateway)
    assert gateway.configured is False


@pytest.mark.asyncio
async def test_mock_adapter_translates_inquiry_to_application_result():
    gateway = MockBillerGateway()

    result = await gateway.inquire(
        biller_code="ELECTRIC",
        service_code="HOME",
        inputs={"mock_bill_amount": "125.50"},
    )

    assert isinstance(result, InquiryResult)
    assert result.bill_amount == Decimal("125.50")
    assert '"biller": "ELECTRIC"' in result.response_payload


@pytest.mark.asyncio
async def test_mock_adapter_rejects_invalid_inquiry_amount():
    gateway = MockBillerGateway()

    with pytest.raises(ValidationError):
        await gateway.inquire(
            biller_code="ELECTRIC",
            service_code="HOME",
            inputs={"mock_bill_amount": "-1"},
        )


@pytest.mark.asyncio
async def test_unconfigured_adapter_fails_safely():
    gateway = UnconfiguredBillerGateway()

    with pytest.raises(IntegrationUnavailableError):
        await gateway.inquire(
            biller_code="ELECTRIC",
            service_code="HOME",
            inputs={},
        )

    with pytest.raises(IntegrationUnavailableError):
        await gateway.pay(
            biller_code="ELECTRIC",
            service_code="HOME",
            reference="REF-1",
            amount=Decimal("10.00"),
            inputs={},
        )


@pytest.mark.asyncio
async def test_mock_adapter_translates_payment_to_application_result():
    gateway = MockBillerGateway()

    result = await gateway.pay(
        biller_code="ELECTRIC",
        service_code="HOME",
        reference="REF-1",
        amount=Decimal("125.50"),
        inputs={},
    )

    assert isinstance(result, PaymentResult)
    assert result.outcome == "success"
    assert result.response_code == "MOCK-00"
