# PayLink – Use Case Diagram

![PayLink Use Case Diagram](use-case-diagram.svg)

**PlantUML source**

```plantuml
@startuml
title PayLink - Use Case Diagram

left to right direction
skinparam packageStyle rectangle
skinparam shadowing false
skinparam linetype ortho

' =========================
' ACTORS
' =========================

actor Customer
actor Admin
actor "Support Employee" as Support
actor Agent
actor "System Administrator" as SysAdmin
actor Auditor
actor "Finance Employee" as Finance

actor "Payment Scheduler" as Scheduler
actor "TopUpNet" as TopUpNet
actor "ElectroCo" as ElectroCo
actor "AquaCo" as AquaCo

' =========================
' PAYLINK SYSTEM
' =========================

rectangle "PayLink System" {

    ' -------------------------
    ' 1. Registration and Wallet
    ' -------------------------

    package "Registration and Wallet Management" {

        usecase "Register Customer" as UC01
        usecase "Request Verification Upgrade" as UC02
        usecase "Approve or Reject\nVerification Request" as UC03

        usecase "View Wallet Balance" as UC04
        usecase "View Transaction History" as UC05
        usecase "Top Up Wallet" as UC06
        usecase "Record Ledger Entry" as UC07
        usecase "Review Ledger Entries" as UC08
    }

    ' -------------------------
    ' 2. Biller Management
    ' -------------------------

    package "Biller and Service Management" {

        usecase "Manage Billers and Services" as UC09
        usecase "View Billers and\nRequired Input Fields" as UC10
    }

    ' -------------------------
    ' 3. Bill Inquiry and Payment
    ' -------------------------

    package "Bill Inquiry and Payment Processing" {

        usecase "Run Bill Inquiry" as UC11
        usecase "Pay Bill Using Wallet" as UC12
        usecase "Prevent Duplicate\nPayment Requests" as UC13
        usecase "Manage Payment Lifecycle" as UC14
        usecase "Hold and Release Funds" as UC15
        usecase "Handle Payment Timeouts\nand Retries" as UC16
        usecase "Process Payment Callbacks" as UC17
        usecase "Integrate with Multiple Billers" as UC18
        usecase "Calculate Service Fees" as UC19
    }

    ' -------------------------
    ' 4. Agent Operations
    ' -------------------------

    package "Agent Operations" {

        usecase "Make Payment on Behalf\nof Customer" as UC20
        usecase "Calculate and Credit\nAgent Commission" as UC21
    }

    ' -------------------------
    ' 5. Security and Limits
    ' -------------------------

    package "Payment Limits and Account Security" {

        usecase "Enforce Payment Limits" as UC22
        usecase "Block Accounts for\nExcessive Payment Activity" as UC23
        usecase "Automatically Unblock Accounts" as UC24
    }

    ' -------------------------
    ' 6. Support Operations
    ' -------------------------

    package "Support Operations" {

        usecase "Search Payment by Reference" as UC25
        usecase "View Complete Payment History" as UC26
        usecase "Block or Unblock Customer Account" as UC27
    }

    ' -------------------------
    ' 7. Notifications
    ' -------------------------

    package "Notifications" {

        usecase "Send Payment Notifications" as UC28
        usecase "Retry Failed Notifications" as UC29
        usecase "Record Undelivered Notifications" as UC30
    }

    ' -------------------------
    ' 8. Administration
    ' -------------------------

    package "Administration and Configuration" {

        usecase "Configure Fees and Limits" as UC31
    }

    ' -------------------------
    ' 9. Auditing
    ' -------------------------

    package "Auditing" {

        usecase "Record Audit Log Entries" as UC32
        usecase "Review Audit Logs" as UC33
    }

    ' -------------------------
    ' 10. Reconciliation
    ' -------------------------

    package "Reconciliation" {

        usecase "Generate Daily\nReconciliation Report" as UC34
        usecase "Compare Payments with\nSettlement Records" as UC35
    }

    ' -------------------------
    ' 11. Refund Management
    ' -------------------------

    package "Refund Management" {

        usecase "Submit Refund Request" as UC36
        usecase "Approve or Reject\nRefund Request" as UC37
        usecase "Process Refund" as UC38
    }

    ' -------------------------
    ' 12. Reporting and Analytics
    ' -------------------------

    package "Reporting and Analytics" {

        usecase "View Daily Biller Reports" as UC39
    }
}

' =========================
' CUSTOMER ASSOCIATIONS
' =========================

Customer --> UC01
Customer --> UC02
Customer --> UC04
Customer --> UC05
Customer --> UC06
Customer --> UC10
Customer --> UC11
Customer --> UC12
Customer --> UC13
Customer --> UC15
Customer --> UC16
Customer --> UC19
Customer --> UC22
Customer --> UC28
Customer --> UC36

' =========================
' ADMIN ASSOCIATIONS
' =========================

Admin --> UC03
Admin --> UC09
Admin --> UC31
Admin --> UC39

' =========================
' SUPPORT ASSOCIATIONS
' =========================

Support --> UC08
Support --> UC25
Support --> UC26
Support --> UC27
Support --> UC37

' =========================
' AGENT ASSOCIATIONS
' =========================

Agent --> UC20
Agent --> UC21

' =========================
' SYSTEM ADMINISTRATOR
' =========================

SysAdmin --> UC23
SysAdmin --> UC24
SysAdmin --> UC29

' =========================
' AUDITOR ASSOCIATIONS
' =========================

Auditor --> UC33

' =========================
' FINANCE ASSOCIATIONS
' =========================

Finance --> UC34

' =========================
' AUTOMATED SYSTEM OPERATIONS
' =========================

Scheduler --> UC16
Scheduler --> UC24
Scheduler --> UC29
Scheduler --> UC34

' =========================
' EXTERNAL BILLER ASSOCIATIONS
' =========================

ElectroCo --> UC18
AquaCo --> UC18
TopUpNet --> UC17
TopUpNet --> UC18

' =========================
' USE CASE RELATIONSHIPS
' =========================

UC02 ..> UC03 : <<include>>

UC12 ..> UC11 : <<include>>
UC12 ..> UC13 : <<include>>
UC12 ..> UC14 : <<include>>
UC12 ..> UC15 : <<include>>
UC12 ..> UC19 : <<include>>
UC12 ..> UC22 : <<include>>

UC14 ..> UC15 : <<include>>
UC14 ..> UC17 : <<include>>
UC14 ..> UC18 : <<include>>

UC16 ..> UC14 : <<include>>

UC20 ..> UC12 : <<include>>
UC20 ..> UC21 : <<include>>

UC23 ..> UC24 : <<include>>

UC29 ..> UC30 : <<include>>

UC34 ..> UC35 : <<include>>

UC37 ..> UC38 : <<include>>

UC12 ..> UC07 : <<include>>
UC06 ..> UC07 : <<include>>

@enduml
```
