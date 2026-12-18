# State Pattern — Payment Lifecycle

## 1. Problem

The original payment lifecycle used a central transition table (`ALLOWED_TRANSITIONS`) and a single `transition_payment()` function. This worked, but all transition rules were stored in one mapping. As the lifecycle grows, adding state-specific behavior can make this central mapping harder to maintain.

## 2. Original implementation

See:
- `before/paylink/modules/payments/states.py`

The original implementation used:
- `PaymentStatus` as a `StrEnum`.
- `ALLOWED_TRANSITIONS` as a dictionary of allowed next statuses.
- `transition_payment()` to validate and apply transitions.

## 3. AI refactoring prompt

"Refactor the payment lifecycle to demonstrate the State design pattern. Replace the centralized transition table with separate state classes that define their permitted transitions. Preserve the existing PaymentStatus StrEnum, status string values, transition_payment() public function, and existing lifecycle rules. Keep the implementation compatible with PaymentService and add tests for allowed transitions, rejected transitions, terminal states, and invalid current statuses."

## 4. Proposed solution

The refactoring introduced:
- `PaymentState` as the base state abstraction.
- Concrete states: `InitiatedState`, `FundsHeldState`, `SentToBillerState`, `UnknownState`, `FailedState`, `CompletedState`, `RejectedState`, and `RefundedState`.
- `_PAYMENT_STATES` to resolve the current state.
- `transition_payment()` as the compatibility entry point used by the existing payment service.

Each state owns its allowed next transitions.

## 5. Critical evaluation

The first implementation attempt replaced `PaymentStatus(StrEnum)` with a plain class. This broke existing code because `PaymentService` accesses enum members through `.value`.

The regression tests exposed this incompatibility. The implementation was corrected to retain `StrEnum` and convert target values safely.

The State pattern introduces more classes and is more verbose than a simple transition table. For a small, stable lifecycle, the original table may be simpler. It becomes more useful when individual states acquire their own behavior or rules.

## 6. Final implementation

See:
- `after/paylink/modules/payments/states.py`
- `after/test_payment_states.py`

The public `transition_payment()` function remains available, so PaymentService does not need to know about the concrete state classes.

## 7. Verification

Command:

`pytest tests/test_payment_states.py tests/test_payment_service.py -q`

Result:

`58 passed in 3.39s`

This verifies the new transition tests and the existing payment-service regression tests.
