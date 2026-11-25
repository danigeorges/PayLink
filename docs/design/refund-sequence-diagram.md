sequenceDiagram
    autonumber

    actor Biller as Biller System
    actor Scheduler as Reconciliation / Retry Scheduler
    participant BillerBoundary as «Boundary»<br/>BillerIntegrationBoundary
    participant Callback as «Entity»<br/>BillerCallback
    participant RefundCtrl as «Control»<br/>PaymentRefundController
    participant Payment as «Entity»<br/>Payment
    participant WalletCtrl as «Control»<br/>WalletController
    participant Hold as «Entity»<br/>WalletHold
    participant Ledger as «Entity»<br/>LedgerEntry
    participant Wallet as «Entity»<br/>Wallet
    participant Audit as «Entity»<br/>AuditLog
    participant NotifCtrl as «Control»<br/>NotificationController
    participant Notification as «Entity»<br/>Notification
    participant NotifBoundary as «Boundary»<br/>NotificationGatewayBoundary
    actor Customer as Customer

    alt Synchronous Biller Refusal
        Biller->>BillerBoundary: sendPaymentResponse(reference, status="FAILED", failureReason)
        activate BillerBoundary
        BillerBoundary->>RefundCtrl: handlePaymentFailure(paymentID, failureReason)
        deactivate BillerBoundary
    else Asynchronous Biller Callback
        Biller->>BillerBoundary: postCallback(externalReference, status="FAILED", rawPayload)
        activate BillerBoundary
        BillerBoundary->>Callback: createCallback(externalReference, status="FAILED", receivedAt=now(), rawPayload)
        activate Callback
        Callback-->>BillerBoundary: callbackSaved(callbackID)
        deactivate Callback
        BillerBoundary->>RefundCtrl: handlePaymentFailure(paymentID, failureReason="BILLER_CALLBACK_FAILED")
        deactivate BillerBoundary
    else Unknown Payment Failed via Retry or Reconciliation
        Scheduler->>RefundCtrl: confirmUnknownPaymentFailed(paymentID, failureReason)
    end

    activate RefundCtrl
    RefundCtrl->>Payment: findAndLockByID(paymentID)
    activate Payment
    Payment-->>RefundCtrl: paymentDetails(status, walletID, customerID, totalAmount)
    deactivate Payment

    alt status in ["FAILED", "REFUNDED"] (Duplicate Event)
        RefundCtrl->>Audit: createLog(actorID=null, actorType="SYSTEM", action="DUPLICATE_FAILURE_IGNORED", entityType="PAYMENT", entityID=paymentID, timestamp=now(), details="Duplicate failure event ignored")
        RefundCtrl-->>BillerBoundary: acknowledgeDuplicate(status=200)
    else status in ["SENT_TO_BILLER", "UNKNOWN"] (Valid Transition)
        RefundCtrl->>Payment: updateStatus(status="FAILED", failureReason)

        RefundCtrl->>WalletCtrl: releaseHold(walletID, paymentID, totalAmount)
        activate WalletCtrl
        WalletCtrl->>Hold: findActiveHold(paymentID, walletID)
        activate Hold
        Hold-->>WalletCtrl: holdDetails(holdID, amount=totalAmount, status="ACTIVE")
        WalletCtrl->>Hold: releaseHold(holdID, status="RELEASED", releasedAt=now())
        Hold-->>WalletCtrl: holdReleased(holdID)
        deactivate Hold

        WalletCtrl->>Ledger: createEntry(walletID, paymentID, amount=totalAmount, entryType="HOLD_RELEASE", direction="CREDIT", createdAt=now(), description="Hold released for failed payment")
        WalletCtrl->>Wallet: recalculateBalances(walletID, amount=totalAmount)
        activate Wallet
        Wallet-->>WalletCtrl: balancesUpdated(availableBalance, heldBalance)
        deactivate Wallet
        WalletCtrl-->>RefundCtrl: holdReleasedSuccess(holdID)
        deactivate WalletCtrl

        RefundCtrl->>Payment: updateStatus(status="REFUNDED")
        RefundCtrl->>Audit: createLog(actorID=null, actorType="SYSTEM", action="PAYMENT_REFUNDED", entityType="PAYMENT", entityID=paymentID, timestamp=now(), details="Released held totalAmount back to availableBalance")

        RefundCtrl->>NotifCtrl: notifyPaymentFailedAndRefunded(customerID, paymentID, totalAmount, failureReason)
        activate NotifCtrl
        NotifCtrl->>Notification: createNotification(customerID, paymentID, channel="SMS", message, status="PENDING", retryCount=0)
        activate Notification
        Notification-->>NotifCtrl: smsNotificationCreated(notificationID=smsNotifID)
        NotifCtrl->>Notification: createNotification(customerID, paymentID, channel="PUSH", message, status="PENDING", retryCount=0)
        Notification-->>NotifCtrl: pushNotificationCreated(notificationID=pushNotifID)
        deactivate Notification

        loop for each notification in [smsNotifID, pushNotifID]
            loop retryCount = 1 to 3 (while status != "DELIVERED")
                NotifCtrl->>NotifBoundary: sendNotification(customerID, channel, message)
                activate NotifBoundary
                NotifBoundary->>Customer: deliverAlert(channel, message)
                NotifBoundary-->>NotifCtrl: deliveryResult(deliveryStatus)
                deactivate NotifBoundary

                alt deliveryStatus == "DELIVERED"
                    NotifCtrl->>Notification: updateStatus(notificationID, status="DELIVERED", sentAt=now())
                else retryCount == 3 and deliveryStatus != "DELIVERED"
                    NotifCtrl->>Notification: updateStatus(notificationID, status="UNDELIVERED", retryCount=3)
                end
            end
        end
        deactivate NotifCtrl
    end
    deactivate RefundCtrl
