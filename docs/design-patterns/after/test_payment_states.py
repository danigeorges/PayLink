from types import SimpleNamespace

import pytest

from paylink.modules.payments.states import PaymentStatus, transition_payment


@pytest.mark.parametrize(
    ("source", "target"),
    [
        ("Initiated", "FundsHeld"),
        ("Initiated", "Rejected"),
        ("FundsHeld", "SentToBiller"),
        ("SentToBiller", "Completed"),
        ("SentToBiller", "Failed"),
        ("SentToBiller", "Unknown"),
        ("Unknown", "Completed"),
        ("Unknown", "Failed"),
        ("Failed", "Refunded"),
    ],
)
def test_allowed_payment_transitions(source, target):
    payment = SimpleNamespace(status=source)

    transition_payment(payment, target)

    assert payment.status == target


@pytest.mark.parametrize(
    ("source", "target"),
    [
        ("Initiated", "Completed"),
        ("FundsHeld", "Failed"),
        ("SentToBiller", "Refunded"),
        ("Unknown", "Refunded"),
        ("Failed", "Completed"),
        ("Completed", "Refunded"),
        ("Rejected", "FundsHeld"),
        ("Refunded", "Completed"),
    ],
)
def test_disallowed_payment_transitions(source, target):
    payment = SimpleNamespace(status=source)

    with pytest.raises(ValueError, match="Invalid payment transition"):
        transition_payment(payment, target)

    assert payment.status == source


def test_transition_accepts_payment_status_enum():
    payment = SimpleNamespace(status=PaymentStatus.INITIATED)

    transition_payment(payment, PaymentStatus.FUNDS_HELD)

    assert payment.status == PaymentStatus.FUNDS_HELD


def test_unknown_current_status_is_rejected():
    payment = SimpleNamespace(status="Unexpected")

    with pytest.raises(ValueError, match="Invalid payment transition"):
        transition_payment(payment, PaymentStatus.COMPLETED)

    assert payment.status == "Unexpected"
