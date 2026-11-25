
# PayLink – User Stories & Acceptance Criteria

This document contains the user stories and acceptance criteria derived from the PayLink functional requirements (FR-1 to FR-28).

Acceptance criteria are written using the Given–When–Then format.

---

# 1. Customer Registration and Verification

## US-01: Customer Registration

**Functional Requirement:** FR-1  
**Priority:** Must

**User Story:**

As a customer, I want to register with PayLink and receive a basic verification level, so that I can pay my bills digitally.

**Acceptance Criteria:**

### Scenario 1: Successful registration

- **Given:** An unregistered customer.
- **When:** They complete registration with valid required information.
- **Then:** PayLink creates their account and assigns basic verification.

### Scenario 2: Invalid or incomplete registration

- **Given:** Registration is incomplete or required information is invalid.
- **When:** The customer submits it.
- **Then:** PayLink does not create the account and indicates what needs correction.

---

## US-02: Customer Verification Upgrade

**Functional Requirement:** FR-2  
**Priority:** Should

**User Story:**

As a customer, I want to request a verified status and have an admin decide whether to accept or reject my request, so that I can have my verification level upgraded if my request is accepted.

**Acceptance Criteria:**

### Scenario 1: Submit verification request

- **Given:** A customer has basic verification.
- **When:** They submit a request for verified status.
- **Then:** PayLink records the request for an admin decision.

### Scenario 2: Approve verification request

- **Given:** A pending request.
- **When:** An admin accepts it.
- **Then:** PayLink upgrades the customer's verification level to verified.

### Scenario 3: Reject verification request

- **Given:** A pending request.
- **When:** An admin rejects it.
- **Then:** PayLink records the rejection and the customer remains at basic verification.

---

# 2. Wallet Management

## US-03: View Wallet Balance

**Functional Requirement:** FR-3  
**Priority:** Must

**User Story:**

As a customer, I want to view my wallet's available balance and held balance, so that I know how much money I can currently spend and how much is reserved for payments that are not yet confirmed.

**Acceptance Criteria:**

### Scenario 1: Display wallet balances

- **Given:** A customer opens their wallet.
- **When:** The wallet balance is displayed.
- **Then:** PayLink shows the available balance and held balance separately.

### Scenario 2: Display held funds

- **Given:** Funds are held for a payment that is not yet confirmed.
- **When:** The customer views their wallet.
- **Then:** Those funds are included in the held balance and are not included in the available balance.

---

## US-04: View Transaction History

**Functional Requirement:** FR-3  
**Priority:** Must

**User Story:**

As a customer, I want to view my wallet's transaction history, including the transaction amount, date, biller, and payment status, so that I can review my past transactions and their outcomes.

**Acceptance Criteria:**

### Scenario 1: Display transaction history

- **Given:** A customer opens transaction history.
- **When:** The history is displayed.
- **Then:** Each transaction shows its amount, date, biller, and payment status.

### Scenario 2: Display current transaction statuses

- **Given:** A customer has completed or pending transactions.
- **When:** They review the history.
- **Then:** The transactions and their current statuses are shown.

---

## US-05: Wallet Top-Up

**Functional Requirement:** FR-4  
**Priority:** Must

**User Story:**

As a customer, I want to top up my wallet using a simulated card or agent cash, so that I have available funds to pay my bills.

**Acceptance Criteria:**

### Scenario 1: Successful simulated card top-up

- **Given:** A customer chooses a simulated card top-up.
- **When:** The top-up succeeds.
- **Then:** The wallet's available balance increases by the top-up amount.

### Scenario 2: Successful agent-cash top-up

- **Given:** A customer chooses an agent-cash top-up.
- **When:** The top-up is recorded successfully.
- **Then:** The wallet's available balance increases by the top-up amount.

### Scenario 3: Failed or incomplete top-up

- **Given:** A top-up fails or is not completed.
- **When:** The customer views their wallet.
- **Then:** The available balance is not increased by that top-up.

---

## US-06: Ledger Recording

**Functional Requirement:** FR-5  
**Priority:** Must

**User Story:**

As a support employee, I want every wallet balance change recorded as a ledger entry, so that I can trace how a balance reached its current value when a customer disputes it.

**Acceptance Criteria:**

### Scenario 1: Record wallet balance change

- **Given:** A wallet balance changes.
- **When:** The change is processed.
- **Then:** PayLink records it as a ledger entry.

### Scenario 2: Review ledger entry

- **Given:** A ledger entry is recorded.
- **When:** A support employee reviews it.
- **Then:** The employee can identify the movement and the amount that changed the wallet balance.

### Scenario 3: Investigate a disputed balance

- **Given:** A customer disputes their wallet balance.
- **When:** A support employee reviews the ledger entries.
- **Then:** The employee can trace how the balance reached its current value.

### Scenario 4: Calculate wallet balance

- **Given:** A wallet has ledger entries.
- **When:** Its balance is calculated.
- **Then:** The balance is calculated from those entries.

---

# 3. Biller and Service Management

## US-07: Manage Billers and Services

**Functional Requirement:** FR-6  
**Priority:** Must

**User Story:**

As an admin, I want to add and integrate new billers and disable a biller in case of maintenance, so that I can manage the billers available in PayLink.

**Acceptance Criteria:**

### Scenario 1: Add a new biller

- **Given:** An admin is managing billers.
- **When:** They add a new biller.
- **Then:** The biller is added to PayLink.

### Scenario 2: Edit an existing biller or service

- **Given:** An existing biller or service.
- **When:** An admin edits it.
- **Then:** The updated information is saved.

### Scenario 3: Disable a biller

- **Given:** A biller is undergoing maintenance.
- **When:** An admin disables it.
- **Then:** Customers can no longer select it for bill payments.

### Scenario 4: Enable a disabled biller

- **Given:** A disabled biller is ready to be used again.
- **When:** An admin enables it.
- **Then:** It becomes available to customers for bill payments.

---

## US-08: View Billers and Required Input Fields

**Functional Requirement:** FR-7  
**Priority:** Must

**User Story:**

As a customer, I want to see the list of billers and the input fields required for each type of bill, so that I know what information I need to provide when paying a bill.

**Acceptance Criteria:**

### Scenario 1: View available billers

- **Given:** A customer opens the biller list.
- **When:** The list is displayed.
- **Then:** The customer can see the billers available in PayLink.

### Scenario 2: View required billing information

- **Given:** A customer selects a biller.
- **When:** The bill's required information is displayed.
- **Then:** The customer can see the input fields needed for that bill type.

### Scenario 3: Display different input fields

- **Given:** Different bill types require different information.
- **When:** A customer selects each bill type.
- **Then:** PayLink displays the corresponding required input fields for that type.

---

# 4. Bill Inquiry and Payment Processing

## US-09: Bill Inquiry

**Functional Requirement:** FR-8  
**Priority:** Must

**User Story:**

As a customer, I want to run a bill inquiry and view the bill amount, service fee, and total amount before paying, so that I know how much money will be deducted from my wallet.

**Acceptance Criteria:**

### Scenario 1: Successful bill inquiry

- **Given:** The customer selects an active biller and enters the required billing information.
- **When:** The customer requests a bill inquiry.
- **Then:** The system retrieves the bill amount from the biller and displays the bill amount, applicable service fee, and total amount before payment.

### Scenario 2: Invalid billing information

- **Given:** The customer enters incorrect or invalid billing information.
- **When:** The customer requests a bill inquiry.
- **Then:** The system displays an appropriate error and does not proceed with the payment.

---

## US-10: Pay a Bill Using Wallet

**Functional Requirement:** FR-9  
**Priority:** Must

**User Story:**

As a customer, I want to pay my utility bills using my digital wallet, so that I can complete payments without visiting the biller's office.

**Acceptance Criteria:**

### Scenario 1: Successful payment

- **Given:** The customer has sufficient available wallet balance and a valid bill inquiry.
- **When:** The customer confirms the payment.
- **Then:** The system initiates the payment, reserves the required funds, and sends the payment request to the selected biller.

### Scenario 2: Insufficient wallet balance

- **Given:** The customer's available wallet balance is insufficient to cover the total payment amount.
- **When:** The customer attempts to pay the bill.
- **Then:** The system rejects the payment and informs the customer that they have insufficient funds.

---

## US-11: Idempotent Payment Requests

**Functional Requirement:** FR-10  
**Priority:** Must

**User Story:**

As a customer, I want repeated payment requests with the same idempotency key to return the original result, so that if network delays or duplicate requests happen, they do not cause me to be charged more than once.

**Acceptance Criteria:**

### Scenario 1: Duplicate payment request

- **Given:** A payment request has already been processed using a specific idempotency key.
- **When:** The same request is submitted again using the same idempotency key.
- **Then:** The system returns the original payment result without creating another payment or charging the customer again.

### Scenario 2: Original payment is still being processed

- **Given:** A payment request with a specific idempotency key has already been submitted but has not yet reached a final result.
- **When:** The same request is submitted again using that key.
- **Then:** The system must not initiate a second payment or reserve the funds again.

---

## US-12: Payment Lifecycle Management

**Functional Requirement:** FR-11  
**Priority:** Must

**User Story:**

As a system, I want every payment to follow the predefined payment lifecycle, so that payment states remain consistent and invalid state transitions are prevented.

**Acceptance Criteria:**

### Scenario 1: Successful payment flow

- **Given:** A payment is in the Initiated state and fraud checks pass with sufficient wallet funds.
- **When:** The payment request is sent to the biller and the biller confirms the payment.
- **Then:** The payment transitions through FundsHeld and SentToBiller to Completed.

### Scenario 2: Rejected payment

- **Given:** A payment is in the Initiated state.
- **When:** Fraud checks fail or the customer has insufficient funds.
- **Then:** The payment transitions to Rejected.

### Scenario 3: Failed payment

- **Given:** A payment is in the SentToBiller state.
- **When:** The biller refuses the payment.
- **Then:** The payment transitions to Failed.

### Scenario 4: Payment timeout

- **Given:** A payment is in the SentToBiller state.
- **When:** The biller does not respond within the allowed timeout.
- **Then:** The payment transitions to Unknown.

### Scenario 5: Resolution of an unknown payment

- **Given:** A payment is in the Unknown state.
- **When:** The biller later confirms or refuses the payment through a callback, retry, or reconciliation result.
- **Then:** The payment transitions to Completed or Failed, respectively.

### Scenario 6: Refund of a failed payment

- **Given:** A payment is in the Failed state.
- **When:** The held funds are released back to the customer's wallet.
- **Then:** The payment transitions to Refunded.

---

## US-13: Holding and Releasing Funds

**Functional Requirement:** FR-12  
**Priority:** Must

**User Story:**

As a customer, I want the system to reserve my payment amount before contacting the biller and release it if the payment fails, so that my wallet balance remains accurate and protected.

**Acceptance Criteria:**

### Scenario 1: Successful fund reservation

- **Given:** The customer has sufficient available wallet balance.
- **When:** A payment passes the required checks and is initiated.
- **Then:** The system moves the payment amount from the available balance to the held balance before calling the biller.

### Scenario 2: Payment failure

- **Given:** The payment amount has already been reserved in the held balance.
- **When:** The biller refuses the payment and the payment becomes Failed.
- **Then:** The system releases the held amount back to the customer's available wallet balance.

### Scenario 3: Payment remains unknown

- **Given:** The payment has been sent to the biller and the funds are held.
- **When:** The biller does not respond within the timeout.
- **Then:** The payment becomes Unknown and the held funds remain reserved until the result is confirmed.

---

## US-14: Handling Payment Timeouts and Retries

**Functional Requirement:** FR-13  
**Priority:** Must

**User Story:**

As a customer, I want the system to handle payment timeouts and retry checking their status, so that uncertain payments can eventually be resolved without incorrectly returning my money.

**Acceptance Criteria:**

### Scenario 1: Payment timeout

- **Given:** A payment request has been sent to a live biller.
- **When:** The biller does not respond within 10 seconds.
- **Then:** The payment status changes to Unknown, the customer is informed that the payment is still being processed, and the held funds remain reserved.

### Scenario 2: Automatic retry

- **Given:** A payment is in the Unknown state.
- **When:** The scheduled retry time is reached.
- **Then:** The system re-queries the payment status according to the retry schedule of 1, 5, and 15 minutes, allowing up to three retries.

### Scenario 3: Payment remains unresolved

- **Given:** The payment is still in the Unknown state after all three retries.
- **When:** No final confirmation is received.
- **Then:** The payment waits for reconciliation instead of being automatically refunded.

---

## US-15: Handling Asynchronous Callbacks from TopUpNet

**Functional Requirement:** FR-14  
**Priority:** Must

**User Story:**

As a system, I want to receive and process asynchronous payment callbacks from TopUpNet while ignoring duplicate callbacks, so that each payment is completed or failed only once.

**Acceptance Criteria:**

### Scenario 1: Successful callback

- **Given:** TopUpNet has initially accepted a payment request and the payment is waiting for confirmation.
- **When:** TopUpNet sends a callback indicating success.
- **Then:** The system updates the payment status to Completed and processes the payment confirmation only once.

### Scenario 2: Failed callback

- **Given:** A payment is waiting for confirmation from TopUpNet.
- **When:** TopUpNet sends a callback indicating failure.
- **Then:** The system updates the payment status to Failed and releases the held funds back to the customer's wallet.

### Scenario 3: Duplicate callback

- **Given:** The system has already processed a callback for a specific payment.
- **When:** TopUpNet sends the same callback again.
- **Then:** The system ignores the duplicate callback and logs it without processing the payment again.

---

## US-16: Supporting Multiple Billers and Integration Formats

**Functional Requirement:** FR-15  
**Priority:** Must

**User Story:**

As a customer, I want to make payments through different supported billers, so that I can pay electricity, water, and mobile services using the same PayLink system.

**Acceptance Criteria:**

### Scenario 1: ElectroCo integration

- **Given:** The customer selects ElectroCo for an electricity payment.
- **When:** The system sends a payment request.
- **Then:** The system communicates with ElectroCo using its REST API and JSON format and handles its immediate payment confirmation.

### Scenario 2: AquaCo integration

- **Given:** The customer selects AquaCo for a water payment.
- **When:** The system sends a payment request.
- **Then:** The system communicates with AquaCo using SOAP-style XML over HTTP and handles its responses and error codes.

### Scenario 3: TopUpNet integration

- **Given:** The customer selects TopUpNet for a mobile top-up.
- **When:** The system sends a payment request.
- **Then:** The system communicates with TopUpNet using REST and JSON, handles its initial acceptance response, and processes the subsequent asynchronous callback.

---

# 5. Fees and Pricing

## US-17: Service Fee Calculation

**Functional Requirement:** FR-16  
**Priority:** Must

**User Story:**

As a customer, I want the system to calculate the correct service fee according to the selected biller's pricing rules and applicable promotions, so that I know the exact total amount before confirming my payment.

**Acceptance Criteria:**

### Scenario 1: Electricity and water payments

- **Given:** The customer selects an electricity or water service.
- **When:** The system calculates the service fee.
- **Then:** A fixed fee of 2.50 EGP is applied.

### Scenario 2: Mobile top-up

- **Given:** The customer selects a mobile top-up service.
- **When:** The system calculates the service fee.
- **Then:** A fee of 1.5% of the top-up amount is applied, with a minimum fee of 1 EGP.

### Scenario 3: Internet payments up to 200 EGP

- **Given:** The customer makes an internet payment with a bill amount of 200 EGP or less.
- **When:** The system calculates the service fee.
- **Then:** A fee of 2 EGP is applied.

### Scenario 4: Internet payments above 200 EGP

- **Given:** The customer makes an internet payment with a bill amount above 200 EGP.
- **When:** The system calculates the service fee.
- **Then:** A fee of 4 EGP is applied.

### Scenario 5: Active promotion

- **Given:** An active promotion is configured for the selected biller and the current date falls within the promotion period.
- **When:** The system calculates the service fee.
- **Then:** The service fee for that biller is 0 EGP.

### Scenario 6: Promotion period has expired

- **Given:** A promotion has ended or has not yet started.
- **When:** The customer makes a payment through the selected biller.
- **Then:** The system applies the regular service fee rules instead of the promotional fee.

### Scenario 7: Accurate monetary calculations

- **Given:** The system calculates a bill amount, service fee, or payment total.
- **When:** It performs the monetary calculations.
- **Then:** It uses exact decimal types rather than floating-point types to avoid precision errors.

---

# 6. Agent Operations

## US-18: Agent Payments and Commission

**Functional Requirement:** FR-17  
**Priority:** Should

**User Story:**

As an Agent, I want to make bill payments on behalf of customers and earn a commission, so that I can provide payment services and receive compensation.

**Acceptance Criteria:**

### Scenario 1: Successful agent payment

- **Given:** An agent is authenticated and has a valid account.
- **When:** The agent successfully completes a payment for a customer.
- **Then:** The system processes the payment, records the agent's identity, and calculates and credits the applicable commission.

---

# 7. Payment Limits and Account Security

## US-19: Payment Limits

**Functional Requirement:** FR-18  
**Priority:** Must

**User Story:**

As a Customer, I want payments exceeding the allowed single-payment or daily limit to be rejected with a clear reason, so that I understand why my payment cannot be processed.

**Acceptance Criteria:**

### Scenario 1: Single-payment limit exceeded

- **Given:** A customer attempts a payment.
- **When:** The payment amount exceeds the maximum single-payment limit.
- **Then:** The system rejects the payment and displays a message explaining that the single-payment limit was exceeded.

### Scenario 2: Daily limit exceeded

- **Given:** A customer has reached the daily payment limit.
- **When:** They attempt another payment that exceeds the remaining daily allowance.
- **Then:** The system rejects the payment and displays a message explaining that the daily limit was exceeded.

---

## US-20: Transaction Frequency Protection

**Functional Requirement:** FR-19  
**Priority:** Should

**User Story:**

As a System Administrator, I want the system to temporarily block accounts that make more than five payments within 60 seconds, so that suspicious payment activity can be prevented.

**Acceptance Criteria:**

### Scenario 1: Payment threshold exceeded

- **Given:** An account has made five payments within a 60-second window.
- **When:** The account attempts a sixth payment within that same window.
- **Then:** The system blocks the account for 10 minutes and rejects further payment attempts.

### Scenario 2: Automatic unblock

- **Given:** An account is temporarily blocked due to the payment threshold.
- **When:** Ten minutes have passed since the block was applied.
- **Then:** The system automatically unblocks the account.

---

# 8. Support Operations

## US-21: Payment Search and History

**Functional Requirement:** FR-20  
**Priority:** Must

**User Story:**

As a Support Employee, I want to search for a payment using its reference number and view its complete history, so that I can investigate customer complaints and resolve payment issues.

**Acceptance Criteria:**

### Scenario 1: Payment found

- **Given:** A support employee is authenticated and has permission to access payment records.
- **When:** They search using a valid payment reference.
- **Then:** The system displays the payment details and its complete history, including status changes and related transactions.

### Scenario 2: Payment not found

- **Given:** A support employee is authenticated.
- **When:** They search using a reference that does not exist.
- **Then:** The system displays a clear message indicating that no payment was found.

---

## US-22: Account Blocking and Unblocking

**Functional Requirement:** FR-21  
**Priority:** Should

**User Story:**

As a Support Employee, I want to block or unblock a customer account, so that I can manage suspicious activity and resolve account access issues.

**Acceptance Criteria:**

### Scenario 1: Block account

- **Given:** A support employee is authenticated and has the required permissions, and the account is active.
- **When:** They block the account.
- **Then:** The system changes its status to blocked and prevents the account from performing restricted operations.

### Scenario 2: Unblock account

- **Given:** An account is blocked and the support employee has the required permissions.
- **When:** They unblock the account.
- **Then:** The system changes its status to active and allows the account to perform permitted operations again.

---

# 9. Notifications

## US-23: Payment Notifications

**Functional Requirement:** FR-22  
**Priority:** Must

**User Story:**

As a Customer, I want to receive SMS and push notifications when my payment succeeds or fails, so that I stay informed about my payment status.

**Acceptance Criteria:**

### Scenario 1: Successful payment notification

- **Given:** A customer has a registered phone number and push notification destination, and a payment is completed successfully.
- **When:** The system records the successful payment completion.
- **Then:** The system sends an SMS and a push notification confirming the successful payment.

### Scenario 2: Failed payment notification

- **Given:** A customer has a registered phone number and push notification destination, and a payment fails.
- **When:** The system records the payment failure.
- **Then:** The system sends an SMS and a push notification informing the customer about the failure.

---

## US-24: Notification Retry

**Functional Requirement:** FR-23  
**Priority:** Should

**User Story:**

As a System Administrator, I want the system to automatically retry failed notifications up to three times, so that temporary delivery failures do not prevent customers from receiving important updates.

**Acceptance Criteria:**

### Scenario 1: Retry failed notification

- **Given:** A notification fails to be delivered.
- **When:** The system detects the delivery failure.
- **Then:** The system retries sending the notification up to three additional times.

### Scenario 2: Mark notification undelivered

- **Given:** The initial delivery attempt and all three retries have failed.
- **When:** The final retry attempt fails.
- **Then:** The system marks the notification as undelivered and records the failure.

---

# 10. Administration and Configuration

## US-25: Dynamic Fee and Limit Configuration

**Functional Requirement:** FR-24  
**Priority:** Should

**User Story:**

As an Admin, I want to update payment fees and transaction limits without redeploying the application, so that I can manage business rules quickly and efficiently.

**Acceptance Criteria:**

### Scenario 1: Save valid configuration

- **Given:** An admin is authenticated and has permission to manage system configurations.
- **When:** They update a fee or transaction limit with a valid value.
- **Then:** The system saves the new configuration and applies it to subsequent applicable transactions without requiring redeployment.

### Scenario 2: Reject invalid configuration

- **Given:** An admin is editing system configuration.
- **When:** They attempt to save an invalid value.
- **Then:** The system rejects the update and displays a validation error.

---

# 11. Auditing

## US-26: Audit Logging

**Functional Requirement:** FR-25  
**Priority:** Must

**User Story:**

As an Auditor, I want every money movement and administrative action to be recorded in an audit log, so that all important system activities can be tracked and investigated.

**Acceptance Criteria:**

### Scenario 1: Record auditable action

- **Given:** A money movement or administrative action occurs.
- **When:** The system processes the action.
- **Then:** The system records an audit entry containing the action type, timestamp, responsible user or system identity, and relevant transaction or entity reference.

### Scenario 2: Review audit entry

- **Given:** An audit entry has been recorded and an auditor is authorized to access the log.
- **When:** The auditor reviews the audit log.
- **Then:** The recorded entry is available for inspection.

---

# 12. Reconciliation

## US-27: Daily Reconciliation

**Functional Requirement:** FR-26  
**Priority:** Should

**User Story:**

As a Finance Employee, I want the system to generate a daily reconciliation report using the settlement file, so that I can identify discrepancies between PayLink transactions and settlement records.

**Acceptance Criteria:**

### Scenario 1: Generate reconciliation report

- **Given:** The settlement file for a particular day is available and valid.
- **When:** The system performs daily reconciliation.
- **Then:** The system compares internal payment records with settlement file records and generates a report showing matched, unmatched, and discrepant transactions.

### Scenario 2: Missing or invalid settlement file

- **Given:** The settlement file is missing or invalid.
- **When:** Reconciliation is triggered.
- **Then:** The system reports the problem instead of generating an incorrect reconciliation result.

---

# 13. Refund Management

## US-28: Refund Requests

**Functional Requirement:** FR-27  
**Priority:** Could

**User Story:**

As a Customer, I want to request a refund for a completed payment, so that I can recover my money when a payment issue occurs.

**Acceptance Criteria:**

### Scenario 1: Submit refund request

- **Given:** A customer has a completed payment.
- **When:** They submit a refund request with the payment reference and reason.
- **Then:** The system creates a refund request with a pending status.

### Scenario 2: Approve refund request

- **Given:** A refund request is pending and a support employee has permission to review it.
- **When:** The support employee approves the request.
- **Then:** The system processes the refund and updates the refund status to approved/completed.

### Scenario 3: Reject refund request

- **Given:** A refund request is pending and a support employee has permission to review it.
- **When:** The support employee rejects the request and provides a reason.
- **Then:** The system updates the refund status to rejected and records the rejection reason.

---

# 14. Reporting and Analytics

## US-29: Daily Biller Reports

**Functional Requirement:** FR-28  
**Priority:** Could

**User Story:**

As an Admin, I want to view daily payment statistics for each biller, so that I can monitor business performance and financial activity.

**Acceptance Criteria:**

### Scenario 1: View daily biller totals

- **Given:** An admin is authenticated and has permission to view reports.
- **When:** They select a specific date and generate the report.
- **Then:** The system displays daily totals for each biller, including the number of payments, fees earned, commissions paid, and failed payments.

### Scenario 2: Biller has no transactions

- **Given:** A selected biller has no transactions on the selected date.
- **When:** The daily report is generated.
- **Then:** The system displays zero values for the relevant totals.

---

# Product Clarification Notes

The following points require confirmation with stakeholders before implementation:

- FR-23 is interpreted as one initial delivery attempt plus up to three additional retries.
- Confirm the payment-limit scope and how payment attempts are counted.
- Confirm the commission calculation rules.
- Confirm refund eligibility rules.
- Confirm notification retry intervals.
