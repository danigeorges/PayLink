# PayLink Domain Class Diagram

This is the conceptual domain model. It focuses on business entities, their important attributes and relationships; it intentionally does not list service methods.


classDiagram
direction LR

class Customer {
  +CustomerId customerId
  +string fullName
  +string phone
  +string email
  +AccountStatus status
  +datetime createdAt
}
class Agent {
  +AgentId agentId
  +string name
  +string phone
  +AccountStatus status
  +decimal commissionBalance
}
class Account {
  +AccountId accountId
  +string username
  +string passwordHash
  +AccountStatus status
  +datetime createdAt
}
class Wallet {
  +WalletId walletId
  +string currency
  +decimal availableBalance
  +decimal heldBalance
  +WalletStatus status
}
class LedgerEntry {
  +LedgerEntryId entryId
  +string reference
  +LedgerEntryType type
  +decimal amount
  +decimal balanceAfter
  +datetime createdAt
}
class WalletHold {
  +HoldId holdId
  +decimal amount
  +HoldStatus status
  +string reason
  +datetime createdAt
  +datetime releasedAt
}
class TopUp {
  +TopUpId topUpId
  +string reference
  +decimal amount
  +TopUpStatus status
  +datetime createdAt
}
class Biller {
  +BillerId billerId
  +string name
  +string code
  +bool isActive
}
class BillerService {
  +ServiceId serviceId
  +string name
  +string code
  +decimal minAmount
  +decimal maxAmount
  +bool isActive
}
class InputField {
  +FieldId fieldId
  +string name
  +string label
  +string dataType
  +bool isRequired
}
class Payment {
  +PaymentId paymentId
  +string reference
  +decimal amount
  +decimal fee
  +decimal totalAmount
  +PaymentStatus status
  +string idempotencyKey
  +datetime createdAt
  +datetime completedAt
}
class BillInquiry {
  +InquiryId inquiryId
  +string reference
  +decimal billAmount
  +string billerResponse
  +datetime createdAt
}
class PaymentAttempt {
  +AttemptId attemptId
  +int attemptNumber
  +string requestPayload
  +string responsePayload
  +string responseCode
  +AttemptStatus status
  +datetime createdAt
}
class BillerCallback {
  +CallbackId callbackId
  +string externalReference
  +string eventType
  +string payload
  +datetime receivedAt
  +bool processed
}
class FeeRule {
  +FeeRuleId feeRuleId
  +string name
  +string calculationType
  +decimal value
  +decimal minFee
  +decimal maxFee
  +bool isActive
}
class Promotion {
  +PromotionId promotionId
  +string code
  +string description
  +decimal discountValue
  +datetime startsAt
  +datetime endsAt
  +bool isActive
}
class Commission {
  +CommissionId commissionId
  +decimal amount
  +CommissionStatus status
  +datetime createdAt
}
class Notification {
  +NotificationId notificationId
  +string channel
  +string message
  +NotificationStatus status
  +datetime sentAt
}
class NotificationTemplate {
  +TemplateId templateId
  +string eventType
  +string channel
  +string content
}
class SettlementFile {
  +SettlementFileId fileId
  +string fileName
  +datetime receivedAt
  +SettlementStatus status
}
class ReconciliationReport {
  +ReportId reportId
  +datetime generatedAt
  +int matchedCount
  +int unmatchedCount
}
class ReconciliationDifference {
  +DifferenceId differenceId
  +string description
  +decimal expectedAmount
  +decimal actualAmount
  +DifferenceStatus status
}
class AuditLog {
  +AuditLogId auditLogId
  +string action
  +string entityType
  +string entityReference
  +string performedBy
  +string reason
  +datetime createdAt
}
class Admin {
  +AdminId adminId
  +string name
  +string email
}
class SupportEmployee {
  +EmployeeId employeeId
  +string name
  +string email
}
class RefundRequest {
  +RefundId refundId
  +string reference
  +decimal amount
  +string reason
  +RefundStatus status
  +datetime createdAt
  +datetime processedAt
}

Customer "1" --> "1" Account : owns
Agent "1" --> "1" Account : owns
Account "1" --> "1..*" Wallet : owns

Wallet "1" --> "0..*" LedgerEntry : records
Wallet "1" --> "0..*" WalletHold : reserves
Wallet "1" --> "0..*" TopUp : receives
Customer "1" --> "0..*" TopUp : initiates

Biller "1" --> "1..*" BillerService : offers
BillerService "1" --> "1..*" InputField : requires

Customer "1" --> "0..*" Payment : makes
Agent "0..1" --> "0..*" Payment : facilitates
Wallet "1" --> "0..*" Payment : funds
BillerService "1" --> "0..*" Payment : paid through

Payment "1" --> "0..*" PaymentAttempt : has
Payment "1" --> "0..*" BillInquiry : has
Payment "1" --> "0..*" BillerCallback : receives
Payment "1" --> "0..*" WalletHold : reserves
Payment "0..1" --> "0..*" LedgerEntry : produces
TopUp "0..1" --> "0..1" LedgerEntry : generates on success

FeeRule "0..1" --> "0..*" Payment : calculates fee
Promotion "0..1" --> "0..*" Payment : discounts

Payment "1" --> "0..1" Commission : generates
Agent "1" --> "0..*" Commission : earns

Payment "1" --> "0..*" Notification : triggers
NotificationTemplate "1" --> "0..*" Notification : formats

SettlementFile "1" --> "0..*" ReconciliationReport : included in
ReconciliationReport "1" --> "0..*" ReconciliationDifference : contains
Payment "0..1" --> "0..*" ReconciliationDifference : concerns

Admin "0..1" --> "0..*" AuditLog : performs
SupportEmployee "0..1" --> "0..*" AuditLog : performs

Payment "1" --> "0..*" RefundRequest : may have
SupportEmployee "0..1" --> "0..*" RefundRequest : handles

note for LedgerEntry "Exactly one source: Payment or TopUp. REFUND entries reference the original Payment. Ledger entries are append-only."
note for Wallet "availableBalance is derived from the wallet ledger. REFUND entries count as credits."
note for Payment "Payment must use a wallet belonging to its Customer. Agent wallets cannot fund payments."
note for Commission "Commission.agent must be the same Agent who facilitated its Payment."
note for AuditLog "Exactly one actor: Admin XOR SupportEmployee."
note for TopUp "Every successful TopUp generates one corresponding LedgerEntry."

## Important modeling decisions

- `Wallet.availableBalance` and `Wallet.heldBalance` are separate. A `WalletHold` represents a reservation of funds while a biller result is pending.
- `LedgerEntry` is the financial source of truth for wallet movements. `AuditLog` is an audit trail for actions and does not replace the ledger.
- `PaymentAttempt` stores individual communication attempts to the biller. `BillerCallback` stores asynchronous responses received from the biller.
- `BillInquiry` represents bill validation/inquiry data; it is separate from the actual `Payment`.
