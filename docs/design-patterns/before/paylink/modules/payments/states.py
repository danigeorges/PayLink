from enum import StrEnum
from typing import Protocol


class PaymentLike(Protocol):
    status: str


class PaymentStatus(StrEnum):
    INITIATED = "Initiated"
    FUNDS_HELD = "FundsHeld"
    SENT_TO_BILLER = "SentToBiller"
    COMPLETED = "Completed"
    FAILED = "Failed"
    UNKNOWN = "Unknown"
    REJECTED = "Rejected"
    REFUNDED = "Refunded"


ALLOWED_TRANSITIONS = {
    PaymentStatus.INITIATED.value: {
        PaymentStatus.FUNDS_HELD.value,
        PaymentStatus.REJECTED.value,
    },
    PaymentStatus.FUNDS_HELD.value: {
        PaymentStatus.SENT_TO_BILLER.value,
    },
    PaymentStatus.SENT_TO_BILLER.value: {
        PaymentStatus.COMPLETED.value,
        PaymentStatus.FAILED.value,
        PaymentStatus.UNKNOWN.value,
    },
    PaymentStatus.UNKNOWN.value: {
        PaymentStatus.COMPLETED.value,
        PaymentStatus.FAILED.value,
    },
    PaymentStatus.FAILED.value: {
        PaymentStatus.REFUNDED.value,
    },
}


def transition_payment(payment: PaymentLike, target: PaymentStatus) -> None:
    allowed = ALLOWED_TRANSITIONS.get(payment.status, set())

    if target.value not in allowed:
        raise ValueError(
            f"Invalid payment transition: {payment.status} -> {target.value}"
        )

    payment.status = target.value
