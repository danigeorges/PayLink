from datetime import datetime
from decimal import Decimal
from uuid import UUID

from sqlalchemy import DateTime, ForeignKey, Numeric, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from paylink.core.model_base import Base
from paylink.core.ids import uuid_pk


class SettlementFile(Base):
    __tablename__ = "settlement_file"
    __table_args__ = ({"schema": "reconciliation"},)

    settlement_file_id: Mapped[UUID] = uuid_pk()
    file_name: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[str] = mapped_column(String(40), nullable=False)
    received_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class ReconciliationReport(Base):
    __tablename__ = "reconciliation_report"
    __table_args__ = ({"schema": "reconciliation"},)

    report_id: Mapped[UUID] = uuid_pk()
    settlement_file_id: Mapped[UUID] = mapped_column(
        ForeignKey("reconciliation.settlement_file.settlement_file_id"), nullable=False
    )
    generated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    matched_count: Mapped[int] = mapped_column(nullable=False, default=0)
    unmatched_count: Mapped[int] = mapped_column(nullable=False, default=0)


class ReconciliationDifference(Base):
    __tablename__ = "reconciliation_difference"
    __table_args__ = ({"schema": "reconciliation"},)

    difference_id: Mapped[UUID] = uuid_pk()
    report_id: Mapped[UUID] = mapped_column(
        ForeignKey("reconciliation.reconciliation_report.report_id"), nullable=False
    )
    payment_id: Mapped[UUID | None] = mapped_column(nullable=True, index=True)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    expected_amount: Mapped[Decimal] = mapped_column(Numeric(18, 2), nullable=False)
    actual_amount: Mapped[Decimal] = mapped_column(Numeric(18, 2), nullable=False)
    status: Mapped[str] = mapped_column(String(40), nullable=False)
