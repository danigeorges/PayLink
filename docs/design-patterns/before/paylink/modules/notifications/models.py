from datetime import datetime
from uuid import UUID

from sqlalchemy import DateTime, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from paylink.core.model_base import Base
from paylink.core.ids import uuid_pk


class NotificationTemplate(Base):
    __tablename__ = "notification_template"
    __table_args__ = ({"schema": "notifications"},)

    template_id: Mapped[UUID] = uuid_pk()
    event_type: Mapped[str] = mapped_column(String(80), nullable=False)
    channel: Mapped[str] = mapped_column(String(40), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)


class Notification(Base):
    __tablename__ = "notification"
    __table_args__ = ({"schema": "notifications"},)

    notification_id: Mapped[UUID] = uuid_pk()
    payment_id: Mapped[UUID] = mapped_column(nullable=False, index=True)
    template_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("notifications.notification_template.template_id"), nullable=True
    )
    customer_id: Mapped[UUID] = mapped_column(nullable=False, index=True)
    channel: Mapped[str] = mapped_column(String(40), nullable=False)
    message: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(String(40), nullable=False)
    sent_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
