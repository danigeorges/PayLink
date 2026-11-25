# PayLink Use-Case Diagram

The diagram shows the main actors and capabilities of the PayLink bill-payment and digital-wallet backend.

```mermaid
flowchart LR
    Customer[Customer]
    Agent[Agent]
    Admin[Administrator]
    Support[Support Employee]
    Auditor[Auditor]
    Finance[Finance Employee]
    Scheduler[Scheduled Worker]
    Biller[External Biller]
    TopUpProvider[Top-up Provider]
    Notifier[Notification Providers]
    Settlement[Settlement Provider]

    subgraph PayLink[PayLink System]
        Register((Register / Sign in))
        Profile((Manage profile))
        Wallet((View wallet and balance))
        TopUp((Top up wallet))
        Billers((Browse billers and services))
        Inquiry((Inquire about a bill))
        Pay((Pay a bill))
        History((View transaction history))
        AgentPay((Pay on behalf of customer))
        Commission((View agent commission))
        Refund((Request / process refund))
        ManageUsers((Manage users and accounts))
        ManageBillers((Manage billers and services))
        ManageRules((Manage fees, limits and promotions))
        SearchPayment((Search payment by reference))
        PaymentHistory((View payment history and status))
        Reconcile((Reconcile settlements))
        Reports((View financial reports))
        Audit((Review audit records))
        Notify((Receive payment notifications))
    end

    Customer --> Register
    Customer --> Profile
    Customer --> Wallet
    Customer --> TopUp
    Customer --> Billers
    Customer --> Inquiry
    Customer --> Pay
    Customer --> History
    Customer --> Refund
    Customer --> Notify

    Agent --> AgentPay
    Agent --> Commission
    Agent --> History
    AgentPay -. uses .-> Pay

    Admin --> ManageUsers
    Admin --> ManageBillers
    Admin --> ManageRules
    Admin --> Reports
    Admin --> Audit

    Support --> SearchPayment
    Support --> PaymentHistory
    Support --> Refund

    Finance --> Reconcile
    Finance --> Reports
    Finance --> History

    Auditor --> Audit
    Auditor --> Reports

    Scheduler --> Reconcile
    Scheduler --> Notify

    TopUpProvider --> TopUp
    Biller --> Inquiry
    Biller --> Pay
    Biller --> Refund
    Settlement --> Reconcile
    Notifier --> Notify
```

## Scope notes

- A customer can make a payment directly or through an agent.
- PayLink communicates with external billers and providers; external systems are not users of the PayLink application UI.
- Support staff can search by payment reference and inspect the payment's history.
- Finance, audit and administration capabilities are separated by responsibility.
