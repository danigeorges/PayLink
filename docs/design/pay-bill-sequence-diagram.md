# Pay-a-Bill Sequence Diagram

```mermaid
sequenceDiagram
    autonumber
    actor Customer
    participant API as PayLink API
    participant Payment as Payment Processing
    participant Idempotency as Idempotency Check
    participant Fraud as Fraud Checks
    participant Fees as Fees and Commissions
    participant Wallet
    participant Ledger
    participant BillerAdapter as Biller Integration
    participant Biller as External Biller
    participant Notify as Notification Service

    Customer->>API: Submit bill payment details + idempotency key
    API->>Payment: Create payment request
    Payment->>Idempotency: Check key and request fingerprint
    alt Duplicate request with same payload
        Idempotency-->>Payment: Return existing payment
        Payment-->>API: Existing payment result
        API-->>Customer: Return existing payment reference/status
    else New request
        Idempotency-->>Payment: Key available
        Payment->>Payment: Validate service and payment limits
        Payment->>Fraud: Evaluate payment risk
        alt Fraud check fails
            Fraud-->>Payment: Rejected
            Payment->>Payment: Set status = Rejected
            Payment-->>API: Rejection reason
            API-->>Customer: Payment rejected
        else Fraud check passes
            Fraud-->>Payment: Approved
            Payment->>Fees: Calculate fee, discount and commission
            Fees-->>Payment: Fee and total amount
            Payment->>Wallet: Check available balance
            alt Insufficient available balance
                Wallet-->>Payment: Insufficient funds
                Payment->>Payment: Set status = Rejected
                Payment-->>API: Insufficient funds
                API-->>Customer: Payment rejected
            else Sufficient available balance
                Wallet->>Wallet: Move amount to held balance
                Wallet->>Ledger: Record hold/reservation entry
                Wallet-->>Payment: Funds held
                Payment->>Payment: Set status = FundsHeld
                Payment->>BillerAdapter: Submit bill payment
                BillerAdapter->>Biller: Send payment request
                alt Biller confirms payment
                    Biller-->>BillerAdapter: Success + biller reference
                    BillerAdapter-->>Payment: Confirmed
                    Payment->>Wallet: Capture held funds
                    Wallet->>Ledger: Record debit / capture entry
                    Wallet-->>Payment: Funds captured
                    Payment->>Payment: Set status = Completed
                    Payment->>Notify: Send success notification
                    Notify-->>Customer: Payment successful
                    Payment-->>API: Completed + reference
                    API-->>Customer: Payment receipt
                else Biller explicitly rejects payment
                    Biller-->>BillerAdapter: Rejection response
                    BillerAdapter-->>Payment: Failed
                    Payment->>Payment: Set status = Failed
                    Payment->>Wallet: Release held funds
                    Wallet->>Ledger: Record hold release entry
                    Wallet-->>Payment: Hold released
                    Payment->>Notify: Send failure notification
                    Notify-->>Customer: Payment failed; funds released
                    Payment-->>API: Failed + reason
                    API-->>Customer: Payment failed
                else Biller response times out / is ambiguous
                    Biller--x BillerAdapter: No definitive response
                    BillerAdapter-->>Payment: Unknown outcome
                    Payment->>Payment: Set status = Unknown
                    Note over Payment,Wallet: Keep funds held until reconciliation confirms the outcome.
                    Payment->>Notify: Send pending-status notification
                    Notify-->>Customer: Payment is being verified
                    Payment-->>API: Unknown / pending confirmation
                    API-->>Customer: Show pending status
                end
            end
        end
    end
```

**Key rule:** a timeout is not proof of failure. For an `Unknown` result, do not release the hold or automatically refund; wait for a definitive biller response or reconciliation.
