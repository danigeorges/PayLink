# Factory Pattern — Biller Gateway Creation

## 1. Problem

The application needs to select a biller gateway implementation
according to configuration without placing implementation-selection
logic inside PaymentService or the payment endpoints.

## 2. Before implementation

The original source is preserved in:

- before/paylink/modules/biller_integration/registry.py
- before/paylink/modules/biller_integration/ports.py

The original get_biller_gateway() function selected MockBillerGateway
when biller_mode was mock and otherwise returned
UnconfiguredBillerGateway.

## 3. AI refactoring prompt

Refactor the existing biller gateway selection into a small,
testable Factory. Preserve get_biller_gateway() as the public
configuration-based entry point so existing router code does not
need to change. Support the existing mock mode, normalize mode
input, and return UnconfiguredBillerGateway for unsupported modes.
Keep the factory simple and avoid adding a dependency injection
framework or changing PaymentService.

## 4. Proposed AI answer

Introduce BillerGatewayFactory with a create(mode) class method and
a mapping from supported mode names to gateway constructors.
Unknown modes return UnconfiguredBillerGateway. Keep
get_biller_gateway() as a wrapper that reads application settings
and delegates to the factory.

## 5. Critique

The Factory centralizes object creation and makes selection testable
without changing the payment router.

The fallback is intentionally safe: an unsupported mode does not
silently select the mock or claim a real integration exists.
The registry currently supports only mock mode because no real
provider adapter is implemented. Additional providers can be added
when their actual integrations exist.

## 6. Final implementation

The final source is preserved in:

- after/paylink/modules/biller_integration/registry.py
- after/paylink/modules/biller_integration/adapters/mock.py

The router continues calling get_biller_gateway(), so its public
integration remains unchanged.

## 7. Verification

Tests verify case-insensitive mock selection, fallback for unknown
modes, and adapter behavior.

Combined Adapter/Factory and payment-service tests: 45 passed.
