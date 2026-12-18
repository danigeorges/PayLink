from abc import ABC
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


class PaymentState(ABC):
    """Base state defining the payment transition behavior."""

    status: PaymentStatus
    allowed_targets: frozenset[PaymentStatus] = frozenset()

    def transition_to(self, target: PaymentStatus) -> str:
        if target not in self.allowed_targets:
            raise ValueError(
                f"Invalid payment transition: {self.status.value} -> {target.value}"
            )
        return target.value


class InitiatedState(PaymentState):
    status = PaymentStatus.INITIATED
    allowed_targets = frozenset({
        PaymentStatus.FUNDS_HELD,
        PaymentStatus.REJECTED,
    })


class FundsHeldState(PaymentState):
    status = PaymentStatus.FUNDS_HELD
    allowed_targets = frozenset({
        PaymentStatus.SENT_TO_BILLER,
    })


class SentToBillerState(PaymentState):
    status = PaymentStatus.SENT_TO_BILLER
    allowed_targets = frozenset({
        PaymentStatus.COMPLETED,
        PaymentStatus.FAILED,
        PaymentStatus.UNKNOWN,
    })


class UnknownState(PaymentState):
    status = PaymentStatus.UNKNOWN
    allowed_targets = frozenset({
        PaymentStatus.COMPLETED,
        PaymentStatus.FAILED,
    })


class FailedState(PaymentState):
    status = PaymentStatus.FAILED
    allowed_targets = frozenset({
        PaymentStatus.REFUNDED,
    })


class CompletedState(PaymentState):
    status = PaymentStatus.COMPLETED


class RejectedState(PaymentState):
    status = PaymentStatus.REJECTED


class RefundedState(PaymentState):
    status = PaymentStatus.REFUNDED


_PAYMENT_STATES: dict[str, PaymentState] = {
    state.status.value: state
    for state in (
        InitiatedState(),
        FundsHeldState(),
        SentToBillerState(),
        UnknownState(),
        FailedState(),
        CompletedState(),
        RejectedState(),
        RefundedState(),
    )
}


def transition_payment(payment: PaymentLike, target: PaymentStatus | str) -> None:
    """Delegate the transition decision to the payment's current state."""
    target_value = target.value if isinstance(target, PaymentStatus) else str(target)

    current_state = _PAYMENT_STATES.get(payment.status)

    if current_state is None:
        raise ValueError(
            f"Invalid payment transition: {payment.status} -> {target_value}"
        )

    try:
        target_status = PaymentStatus(target_value)
    except ValueError:
        raise ValueError(
            f"Invalid payment transition: {payment.status} -> {target_value}"
        ) from None

    payment.status = current_state.transition_to(target_status)
