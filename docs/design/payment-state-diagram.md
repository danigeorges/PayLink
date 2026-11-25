# Payment State Diagram

```mermaid
stateDiagram-v2
    [*] --> Initiated

    Initiated --> Rejected: Fraud check fails
    Initiated --> Rejected: Insufficient funds
    Initiated --> FundsHeld: Fraud passes and funds are available

    FundsHeld --> SentToBiller: Payment request submitted

    SentToBiller --> Completed: Biller confirms success
    SentToBiller --> Failed: Biller explicitly rejects
    SentToBiller --> Unknown: Timeout / ambiguous response

    Unknown --> Completed: Reconciliation confirms success
    Unknown --> Failed: Reconciliation confirms failure

    Failed --> Refunded: Held funds released / refund completed

    Completed --> [*]
    Rejected --> [*]
    Refunded --> [*]
```

## State meanings

| State | Meaning |
|---|---|
| `Initiated` | Payment request has been accepted for processing. |
| `FundsHeld` | Required funds are reserved in the wallet. |
| `SentToBiller` | PayLink has submitted the payment to the external biller. |
| `Unknown` | No definitive biller result was received; the outcome is pending reconciliation. |
| `Completed` | The biller confirmed successful payment. |
| `Failed` | The biller definitively rejected or failed the payment. |
| `Rejected` | PayLink rejected the request before sending it to the biller. |
| `Refunded` | The failed payment's held funds have been released back to the wallet. |

**Final states:** `Completed`, `Rejected`, and `Refunded`.

**Critical rule:** `Unknown` is not a failure state. It can transition to `Completed` or `Failed` after reconciliation, but it must not transition directly to `Refunded`.
