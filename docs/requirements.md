# PayLink – Requirements Documentation

## Problem Summary

PayLink is an Egyptian bill-payment company whose customers pay electricity, water, mobile and internet bills from a digital wallet, through its app or at agent terminals. This project builds the backend that lets customers pay billers from their wallets and tracks every payment to a confirmed outcome, holding funds until the biller confirms.

Because the system holds customers' money, charging a customer twice, or for a payment the biller never received, would cost PayLink money and trust, and may bring regulatory attention. Management therefore requires correct money handling, easy addition of new billers (including planned changes to a biller's API), and readiness for peak-day load.

The scope covers wallets, the biller catalog, payment processing, biller integration, fees and commissions and notifications, with fraud checks and nightly reconciliation as extras. The core difficulty is failure: duplicate requests, timeouts, simultaneous payments, refusals, delayed confirmations and records that disagree with the biller's. Balances are therefore never stored directly but computed from ledger entries that record every money movement.

## Stakeholders

### External Stakeholders

| Stakeholder | Description |
| --- | --- |
| Customers | Customers with bills to pay |
| Billers | Billers receiving payments |
| Agents | Agents providing access to PayLink |

### Internal Stakeholders

| Stakeholder | Description |
| --- | --- |
| PayLink | The company operating the system |
| Support Employees | Employees supporting customers and system use |
| Admins | Administrators of the system |
| Engineering Team | Team developing and maintaining the backend |

**Assumption:** Regulators would be present as a result of system failure, not by affecting the system nor being affected by it directly. Therefore, they are not considered stakeholders.

## Functional Requirements

The following functional requirements are taken from Section 3.2 of the project brief.

| ID | Requirement | Priority |
| --- | --- | --- |
| FR-1 | A customer can register and has a basic verification level. | Must |
| FR-2 | A customer can be upgraded to verified, which raises limits. | Should |
| FR-3 | A customer can view wallet balance (available and held) and transaction history. | Must |
| FR-4 | A customer can top up the wallet (simulated card or agent cash). | Must |
| FR-5 | Every balance change creates a ledger entry; balances are computed from the ledger. | Must |
| FR-6 | An admin can add, edit and disable billers and services. | Must |
| FR-7 | A customer can see the list of billers and the input fields each requires. | Must |
| FR-8 | A customer can run a bill inquiry and see the amount, fee and total before paying. | Must |
| FR-9 | A customer can pay a bill from the wallet. | Must |
| FR-10 | A repeated request with the same idempotency key returns the original result. | Must |
| FR-11 | A payment follows the life cycle in section 2.5 and no other transitions. | Must |
| FR-12 | Funds are held before the biller is called and released if the payment fails. | Must |
| FR-13 | A payment that times out becomes Unknown and is re-queried by the retry rules. | Must |
| FR-14 | The system accepts asynchronous callbacks from TopUpNet and ignores duplicates. | Must |
| FR-15 | The system supports at least 3 billers with different formats (ElectroCo, AquaCo, TopUpNet); NetCo batch is optional. | Must |
| FR-16 | Fees follow the rules in section 2.6, including the promotion period. | Must |
| FR-17 | An agent can pay on behalf of a customer and earns commission. | Should |
| FR-18 | Payments above the single-payment limit or the daily limit are rejected with a clear reason. | Must |
| FR-19 | More than 5 payments in 60 seconds blocks the account for 10 minutes. | Should |
| FR-20 | A support employee can search a payment by reference and see its full history. | Must |
| FR-21 | A support employee can block and unblock an account. | Should |
| FR-22 | A customer receives an SMS and a push message on completion and on failure. | Must |
| FR-23 | Failed notifications are retried 3 times then marked undelivered. | Should |
| FR-24 | An admin can edit fee and limit values without redeploying. | Should |
| FR-25 | Every money movement and admin action is written to an audit log. | Must |
| FR-26 | The system produces a daily reconciliation report from a settlement file. | Should |
| FR-27 | A customer can request a refund of a completed payment; support approves it. | Could |
| FR-28 | An admin can view daily totals: payments, fees earned, commissions paid, failures per biller. | Could |


### Non-Functional Requirements

This section defines the non-functional requirements of the PayLink system, describing its expected quality attributes and priorities.

**NFR-01 – Correctness**

The system **must** never charge a customer twice for the same payment or allow their wallet balance to become negative.

**Priority:** Must

**NFR-02 – Performance**

PayLink **should** handle 100 payment requests every second continuously for one minute when tested against mock billers.

**Priority:** Should

**NFR-03 – Resilience**

If a biller becomes unavailable, customers **should** still be able to pay their other bills through the other available billers.

**Priority:** Should

**NFR-04 – Modifiability**

The system **should** be designed so that adding a new biller doesn't require modifying existing modules such as Payment Processing or Accounts and Wallet.

**Priority:** Should

**NFR-05 – Auditability**

Every time money moves in the system, there **must** be a record explaining who performed the action, when it happened, and why.

**Priority:** Must

**NFR-06 – Testability**

The system's business logic **should** be sufficiently testable, with at least 70% of its executable lines covered by automated tests.

**Priority:** Should

## Requirements Priorities

- Must: Essential requirements.
- Should: Important requirements.
- Could: Optional requirements.
