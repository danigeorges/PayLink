# PayLink Database ER Diagram

The ER diagram is a proposed relational mapping of the PayLink domain model. Primary keys are marked `PK`; foreign keys are marked `FK`.

```mermaid
erDiagram
    CUSTOMER {
        uuid customer_id PK
        uuid account_id FK
        uuid wallet_id FK
        string full_name
        string phone
        string email
        string status
        datetime created_at
    }
    AGENT {
        uuid agent_id PK
        uuid account_id FK
        uuid wallet_id FK
        string name
        string phone
        string status
        datetime created_at
    }
    ACCOUNT {
        uuid account_id PK
        string username
        string password_hash
        string status
        datetime created_at
    }
    WALLET {
        uuid wallet_id PK
        string currency
        decimal available_balance
        decimal held_balance
        string status
        datetime created_at
    }
    LEDGER_ENTRY {
        uuid ledger_entry_id PK
        uuid wallet_id FK
        uuid payment_id FK
        uuid top_up_id FK
        uuid refund_id FK
        string reference
        string entry_type
        decimal amount
        decimal balance_after
        datetime created_at
    }
    WALLET_HOLD {
        uuid hold_id PK
        uuid wallet_id FK
        uuid payment_id FK
        decimal amount
        string status
        string reason
        datetime created_at
        datetime released_at
    }
    TOP_UP {
        uuid top_up_id PK
        uuid wallet_id FK
        uuid customer_id FK
        string reference
        decimal amount
        string status
        datetime created_at
    }
    BILLER {
        uuid biller_id PK
        string name
        string code
        boolean is_active
    }
    BILLER_SERVICE {
        uuid service_id PK
        uuid biller_id FK
        uuid fee_rule_id FK
        string name
        string code
        decimal min_amount
        decimal max_amount
        boolean is_active
    }
    INPUT_FIELD {
        uuid field_id PK
        uuid service_id FK
        string name
        string label
        string data_type
        boolean is_required
    }
    PAYMENT {
        uuid payment_id PK
        uuid customer_id FK
        uuid agent_id FK
        uuid wallet_id FK
        uuid service_id FK
        string reference
        string idempotency_key
        decimal amount
        decimal fee
        decimal total_amount
        string status
        datetime created_at
        datetime completed_at
    }
    BILL_INQUIRY {
        uuid inquiry_id PK
        uuid customer_id FK
        uuid service_id FK
        uuid payment_id FK
        string reference
        decimal bill_amount
        string biller_response
        datetime created_at
    }
    BILL_INQUIRY_INPUT {
        uuid inquiry_input_id PK
        uuid inquiry_id FK
        uuid field_id FK
        string input_value
    }
    PAYMENT_ATTEMPT {
        uuid attempt_id PK
        uuid payment_id FK
        int attempt_number
        string request_payload
        string response_payload
        string response_code
        string status
        datetime created_at
    }
    BILLER_CALLBACK {
        uuid callback_id PK
        uuid payment_id FK
        string external_reference
        string event_type
        string payload
        boolean processed
        datetime received_at
    }
    FEE_RULE {
        uuid fee_rule_id PK
        string name
        string calculation_type
        decimal value
        decimal min_fee
        decimal max_fee
        boolean is_active
    }
    PROMOTION {
        uuid promotion_id PK
        string code
        string description
        decimal discount_value
        datetime starts_at
        datetime ends_at
        boolean is_active
    }
    PAYMENT_PROMOTION {
        uuid payment_id PK, FK
        uuid promotion_id PK, FK
    }
    COMMISSION {
        uuid commission_id PK
        uuid payment_id FK
        uuid agent_id FK
        decimal amount
        string status
        datetime created_at
    }
    NOTIFICATION_TEMPLATE {
        uuid template_id PK
        string event_type
        string channel
        string content
    }
    NOTIFICATION {
        uuid notification_id PK
        uuid payment_id FK
        uuid template_id FK
        uuid customer_id FK
        string channel
        string message
        string status
        datetime sent_at
    }
    SETTLEMENT_FILE {
        uuid settlement_file_id PK
        string file_name
        string status
        datetime received_at
    }
    RECONCILIATION_REPORT {
        uuid report_id PK
        uuid settlement_file_id FK
        datetime generated_at
        int matched_count
        int unmatched_count
    }
    RECONCILIATION_DIFFERENCE {
        uuid difference_id PK
        uuid report_id FK
        uuid payment_id FK
        string description
        decimal expected_amount
        decimal actual_amount
        string status
    }
    ADMIN {
        uuid admin_id PK
        string name
        string email
    }
    SUPPORT_EMPLOYEE {
        uuid employee_id PK
        string name
        string email
    }
    AUDIT_LOG {
        uuid audit_log_id PK
        uuid admin_id FK
        uuid employee_id FK
        string action
        string entity_type
        string entity_reference
        string performed_by
        string reason
        datetime created_at
    }
    REFUND_REQUEST {
        uuid refund_id PK
        uuid payment_id FK
        uuid employee_id FK
        string reference
        decimal amount
        string reason
        string status
        datetime created_at
        datetime processed_at
    }

    ACCOUNT ||--o| CUSTOMER : account_for
    ACCOUNT ||--o| AGENT : account_for
    WALLET ||--o| CUSTOMER : customer_wallet
    WALLET ||--o| AGENT : agent_wallet
    WALLET ||--o{ LEDGER_ENTRY : records
    WALLET ||--o{ WALLET_HOLD : reserves
    PAYMENT ||--o{ WALLET_HOLD : creates
    PAYMENT ||--o{ LEDGER_ENTRY : produces
    WALLET ||--o{ TOP_UP : receives
    CUSTOMER ||--o{ TOP_UP : initiates
    TOP_UP ||--o| LEDGER_ENTRY : generates
    BILLER ||--|{ BILLER_SERVICE : offers
    BILLER_SERVICE ||--|{ INPUT_FIELD : requires
    FEE_RULE o|--o{ BILLER_SERVICE : applies_to
    CUSTOMER ||--o{ PAYMENT : makes
    AGENT o|--o{ PAYMENT : facilitates
    WALLET ||--o{ PAYMENT : funds
    BILLER_SERVICE ||--o{ PAYMENT : receives
    CUSTOMER ||--o{ BILL_INQUIRY : requests
    BILLER_SERVICE ||--o{ BILL_INQUIRY : inquires_about
    PAYMENT o|--o| BILL_INQUIRY : results_from
    BILL_INQUIRY ||--o{ BILL_INQUIRY_INPUT : contains
    INPUT_FIELD ||--o{ BILL_INQUIRY_INPUT : identifies
    PAYMENT ||--o{ PAYMENT_ATTEMPT : attempts
    PAYMENT ||--o{ BILLER_CALLBACK : receives
    PAYMENT ||--o| COMMISSION : generates
    AGENT ||--o{ COMMISSION : earns
    PAYMENT ||--o{ NOTIFICATION : triggers
    CUSTOMER ||--o{ NOTIFICATION : receives
    NOTIFICATION_TEMPLATE ||--o{ NOTIFICATION : formats
    PAYMENT ||--o{ PAYMENT_PROMOTION : applies
    PROMOTION ||--o{ PAYMENT_PROMOTION : used_by
    SETTLEMENT_FILE ||--o{ RECONCILIATION_REPORT : included_in
    RECONCILIATION_REPORT ||--o{ RECONCILIATION_DIFFERENCE : contains
    PAYMENT o|--o{ RECONCILIATION_DIFFERENCE : may_match
    PAYMENT ||--o{ REFUND_REQUEST : may_have
    SUPPORT_EMPLOYEE o|--o{ REFUND_REQUEST : handles
    REFUND_REQUEST ||--o| LEDGER_ENTRY : generates
    ADMIN o|--o{ AUDIT_LOG : performs
    SUPPORT_EMPLOYEE o|--o{ AUDIT_LOG : performs
```

## Database design notes

- Store money using an exact decimal type, never floating point.
- Enforce uniqueness for payment references and idempotency keys in their appropriate scope.
- Keep wallet balance changes traceable through immutable ledger entries. Do not use the audit log as the financial ledger.
- The `WALLET_HOLD` row tracks reserved funds while a payment is awaiting a definitive biller result.
- The `PAYMENT_PROMOTION` junction table supports a many-to-many relationship if the final business rules permit multiple promotions per payment.
- This is a proposed Phase 1 ER model. Confirm optionality, uniqueness scopes, and whether each relationship is one-to-one or one-to-many with the final requirements before implementing migrations.
