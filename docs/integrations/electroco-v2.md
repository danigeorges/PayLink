# ElectroCo API v2

- Isolated BillerGateway adapter.
- API version: v2.
- Inquiry amount: bill_amount_piasters.
- Payment amount: amount_piasters.
- Currency: EGP.
- Conversion: 1 EGP = 100 piasters.
- HMAC-SHA256 request signatures.
- Signature field: request_signature.
- Canonical JSON: sorted keys, compact separators, UTF-8.
- Configuration: BILLER_MODE=electroco_v2.
- Secret: ELECTROCO_V2_SECRET.
- Other billers retain the existing mock gateway.
- This is a simulated v2 integration, not a live HTTP connection.

## Demo
Run from backend-temp:
python -u demo_electroco_v2.py

## Tests
python -m pytest -q tests/test_electroco_v2.py tests/test_biller_gateway_patterns.py
