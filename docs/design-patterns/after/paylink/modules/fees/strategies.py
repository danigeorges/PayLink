from decimal import Decimal
from typing import Protocol


class FeeCalculationStrategy(Protocol):
    def calculate(
        self, *, amount: Decimal, value: Decimal,
        minimum: Decimal, maximum: Decimal,
    ) -> Decimal:
        ...


class FixedFeeStrategy:
    def calculate(self, *, amount: Decimal, value: Decimal,
                  minimum: Decimal, maximum: Decimal) -> Decimal:
        return value


class PercentageFeeStrategy:
    def calculate(self, *, amount: Decimal, value: Decimal,
                  minimum: Decimal, maximum: Decimal) -> Decimal:
        return amount * value / Decimal("100")


class TieredFeeStrategy:
    def calculate(self, *, amount: Decimal, value: Decimal,
                  minimum: Decimal, maximum: Decimal) -> Decimal:
        return minimum if amount <= value else maximum


FEE_STRATEGIES: dict[str, FeeCalculationStrategy] = {
    "fixed": FixedFeeStrategy(),
    "percentage": PercentageFeeStrategy(),
    "tiered": TieredFeeStrategy(),
}
