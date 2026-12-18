from collections.abc import Callable

from paylink.core.config import settings
from paylink.modules.biller_integration.adapters.mock import (
    MockBillerGateway,
    UnconfiguredBillerGateway,
)
from paylink.modules.biller_integration.ports import BillerGateway


class BillerGatewayFactory:
    """Create the configured biller gateway implementation."""

    _factories: dict[str, Callable[[], BillerGateway]] = {
        "mock": MockBillerGateway,
    }

    @classmethod
    def create(cls, mode: str) -> BillerGateway:
        factory = cls._factories.get(mode.strip().lower())
        if factory is None:
            return UnconfiguredBillerGateway()
        return factory()


def get_biller_gateway() -> BillerGateway:
    """Return the gateway selected by application configuration."""
    return BillerGatewayFactory.create(settings.biller_mode)
