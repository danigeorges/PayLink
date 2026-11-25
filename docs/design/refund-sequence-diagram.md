# Refund a Failed Payment – Sequence Diagram

This sequence covers a payment that the biller has definitively reported as failed after PayLink had reserved the customer's funds.

```mermaid
sequenceDiagram
    autonumber
    actor Customer
    participant Biller as External Biller
    participant Callback as Biller Callback Handler
    participant Payment as Payment Processing
    participant Wallet
    participant Ledger
    participant Refund as Refund Processing
    participant Notify as Notification Service

    Biller->>Callback: Send definitive failure result
    Callback->>Payment: Report payment failure + biller reference
    Payment->>Payment: Verify callback and correlate payment
    Payment->>Payment: Set payment status = Failed
    Payment->>Refund: Start refund / release process
    Refund->>Wallet: Release payment hold
    Wallet->>Wallet: Decrease held balance
    Wallet->>Wallet: Restore available balance
    Wallet->>Ledger: Record hold-release credit entry
    Ledger-->>Wallet: Entry recorded
    Wallet-->>Refund: Funds released
    Refund->>Refund: Mark refund/release as Refunded
    Refund->>Payment: Confirm refund completion
    Payment->>Payment: Set payment status = Refunded
    Payment->>Notify: Send refund notification
    Notify-->>Customer: Payment failed; funds returned
    Payment-->>Customer: Updated payment status and reference
```

## Important safeguards

- Process the release/refund idempotently so duplicate callbacks cannot credit the wallet more than once.
- Verify the callback authenticity and match it to the original payment before changing balances.
- A payment in `Unknown` status must not be automatically refunded. First reconcile it with the biller and obtain a definitive failure result.
- Keep the payment, refund/release record, ledger entry and audit information traceable by reference.
