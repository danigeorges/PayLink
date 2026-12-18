# Strategy Pattern — Fee Calculation

## 1. Problem

The original `FeeService` used conditional branches to calculate fixed,
percentage, and tiered fees. Adding another calculation type would require
modifying this service and extending its conditional logic.

## 2. Before implementation

The original implementation is preserved in:

- `before/paylink/modules/fees/service.py`
- `before/paylink/modules/fees/ports.py`

The original service selected the calculation using `if/elif` branches.

## 3. AI refactoring prompt

Refactor the existing PayLink FeeService using the Strategy design pattern.
Extract fixed, percentage, and tiered fee calculations into separate
interchangeable strategy implementations. Keep FeeService responsible for
database access, rule validation, and strategy selection. Preserve the
existing public calculate() signature, Decimal precision and money
normalization, minimum and maximum limits, tier threshold behavior, and
existing exceptions. Do not change database models, API contracts, or
payment-service integration. Avoid unnecessary abstractions.

## 4. Proposed AI answer

Introduce a FeeCalculationStrategy protocol and three implementations:
FixedFeeStrategy, PercentageFeeStrategy, and TieredFeeStrategy.
Use a strategy registry keyed by calculation type. FeeService loads and
validates the rule, selects the matching strategy, delegates calculation,
and applies the configured fee bounds.

## 5. Critique of the proposed answer

The separation is appropriate and reduces conditional calculation logic.
However:

- The tiered strategy must preserve the original `amount <= threshold`
  boundary.
- Missing and inactive rules must continue raising NotFoundError.
- Unknown calculation types must continue raising ValidationError.
- Minimum and maximum validation must remain in FeeService.
- Strategy implementations should not access the database.
- The common strategy interface passes fee bounds even though fixed and
  percentage strategies do not use them. This is a small consistency
  trade-off in exchange for a simple interchangeable contract.

## 6. Final implementation

The final implementation is preserved in:

- `after/paylink/modules/fees/service.py`
- `after/paylink/modules/fees/strategies.py`

FeeService now delegates the calculation to the selected strategy.
Database access, rule validation, fee bounds, and money normalization
remain in FeeService.

## 7. Verification

Existing fee-service tests: 10 passed.
Direct strategy tests: 4 passed.
Combined result: 14 passed.

The tests cover fixed fees, percentage fees, minimum and maximum limits,
tier thresholds, missing and inactive rules, unsupported types, and
the no-fee case.
