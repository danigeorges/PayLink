from decimal import Decimal
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from paylink.core.errors import NotFoundError, ValidationError
from paylink.core.money import money
from paylink.modules.fees.models import FeeRule


class FeeService:
    """Calculate configured fixed, percentage, and tiered service fees."""

    async def calculate(
        self,
        session: AsyncSession,
        *,
        fee_rule_id: UUID | None,
        amount: Decimal,
    ) -> Decimal:
        amount = money(amount)

        if amount <= Decimal("0.00"):
            raise ValidationError("Fee calculation amount must be positive")

        if fee_rule_id is None:
            return Decimal("0.00")

        rule = await session.get(FeeRule, fee_rule_id)

        if rule is None or not rule.is_active:
            raise NotFoundError("The service fee rule is missing or inactive")

        calculation_type = rule.calculation_type.strip().lower()
        value = Decimal(rule.value)
        minimum = Decimal(rule.min_fee)
        maximum = Decimal(rule.max_fee)

        if minimum < 0 or maximum < minimum:
            raise ValidationError("Fee rule has invalid minimum or maximum values")

        if calculation_type == "fixed":
            fee = value

        elif calculation_type == "percentage":
            fee = amount * value / Decimal("100")

        elif calculation_type == "tiered":
            # value is the threshold; min_fee and max_fee are the
            # lower-tier and upper-tier fees respectively.
            fee = minimum if amount <= value else maximum
            return money(fee)

        else:
            raise ValidationError(
                f"Unsupported fee calculation type: {rule.calculation_type}"
            )

        fee = max(minimum, min(fee, maximum))
        return money(fee)
