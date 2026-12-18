from decimal import Decimal
from typing import Protocol
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession


class FeeCalculationPort(Protocol):
    async def calculate(
        self, session: AsyncSession, *, fee_rule_id: UUID | None, amount: Decimal
    ) -> Decimal: ...
