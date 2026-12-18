from paylink.core.config import settings
from paylink.modules.biller_integration.adapters.mock import MockBillerGateway, UnconfiguredBillerGateway
from paylink.modules.biller_integration.ports import BillerGateway


def get_biller_gateway() -> BillerGateway:
    if settings.biller_mode.lower() == "mock":
        return MockBillerGateway()
    return UnconfiguredBillerGateway()
