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

This section contains the functional requirements of the PayLink system.

## Non-Functional Requirements

This section contains the non-functional requirements related to security, performance, reliability, scalability, and maintainability.

## Requirements Priorities

- Must: Essential requirements.
- Should: Important requirements.
- Could: Optional requirements.
