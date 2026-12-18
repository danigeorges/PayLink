# Adapter Pattern — Biller Integration

## 1. Problem

PaymentService must communicate with a biller without depending on a
specific provider implementation or provider-specific response format.

## 2. Before implementation

The original source is preserved in:

- before/paylink/modules/biller_integration/ports.py
- before/paylink/modules/biller_integration/adapters/mock.py

The original design already introduced a BillerGateway protocol and
a mock implementation. The mock translated its simulated inquiry and
payment results into InquiryResult and PaymentResult.

## 3. AI refactoring prompt

Review the existing PayLink biller integration boundary as an Adapter
pattern. Keep PaymentService dependent on the BillerGateway protocol,
not on provider-specific implementations. Preserve the inquiry and
payment contracts, validation behavior, and safe failure behavior.
Do not invent a real external provider API. Improve clarity where
necessary without adding unnecessary abstractions.

## 4. Proposed AI answer

Retain BillerGateway as the application-facing port. Keep
MockBillerGateway as an adapter that translates mock inputs and
responses into the application's result objects. Keep
UnconfiguredBillerGateway as a safe implementation that reports
integration unavailability when no real provider is configured.

## 5. Critique

The Adapter boundary is appropriate because payment logic does not
need to know how a provider communicates.

The mock is intentionally not a production integration. Its synthetic
success response must not be presented as a real biller payment.
A real provider adapter would still need provider-specific request
mapping, authentication, response classification, timeout handling,
and error translation.

The existing protocol and adapter structure were already present;
this work clarifies and preserves that design rather than claiming
the pattern was newly invented.

## 6. Final implementation

The final source is preserved in:

- after/paylink/modules/biller_integration/ports.py
- after/paylink/modules/biller_integration/adapters/mock.py

PaymentService continues to consume BillerGateway through dependency
injection.

## 7. Verification

The Adapter/Factory test file contains tests for inquiry translation,
payment translation, invalid mock input, and safe unconfigured behavior.

Combined Adapter/Factory and payment-service tests: 45 passed.
