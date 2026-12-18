import asyncio
import json
from datetime import datetime, timezone
from decimal import Decimal
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from paylink.core.errors import (
    ConflictError, InsufficientFundsError, IntegrationUnavailableError,
    NotFoundError, ValidationError,
)
from paylink.core.ids import new_id
from paylink.core.money import money
from paylink.modules.biller_integration.ports import BillerGateway, PaymentResult
from paylink.modules.payments.models import (
    BillInquiry, BillInquiryInput, Payment, PaymentAttempt,
)
from paylink.modules.payments.states import PaymentStatus, transition_payment
from paylink.modules.audit.ports import AuditPort
from paylink.modules.catalog.ports import CatalogPort
from paylink.modules.fees.ports import FeeCalculationPort
from paylink.modules.wallet.ports import WalletPort


class PaymentService:
    def __init__(
        self, gateway: BillerGateway, wallet_port: WalletPort,
        catalog_port: CatalogPort, fee_calculator: FeeCalculationPort,
        audit_port: AuditPort, timeout_seconds: float = 5.0,
    ) -> None:
        self.gateway = gateway
        self.wallets = wallet_port
        self.catalog = catalog_port
        self.fees = fee_calculator
        self.audit = audit_port
        if timeout_seconds <= 0:
            raise ValueError("Biller timeout must be greater than zero")
        self.timeout_seconds = timeout_seconds

    async def _find_idempotent_payment(
        self,
        session: AsyncSession,
        *,
        idempotency_key: str,
        inquiry_id: UUID,
        wallet_id: UUID,
        agent_id: UUID | None,
    ) -> Payment | None:
        """Return the original payment only when the key is reused for the same request.

        A key collision with a different inquiry, wallet, or agent must not disclose
        another payment or silently return an unrelated result.
        """
        result = await session.execute(
            select(Payment).where(Payment.idempotency_key == idempotency_key)
        )
        existing = result.scalar_one_or_none()
        if existing is None:
            return None

        inquiry_result = await session.execute(
            select(BillInquiry).where(BillInquiry.payment_id == existing.payment_id)
        )
        original_inquiry = inquiry_result.scalar_one_or_none()
        same_request = (
            original_inquiry is not None
            and original_inquiry.inquiry_id == inquiry_id
            and existing.wallet_id == wallet_id
            and existing.agent_id == agent_id
        )
        if not same_request:
            raise ConflictError(
                "Idempotency-Key has already been used for a different payment request"
            )
        return existing

    async def create_inquiry(
        self, session: AsyncSession, *, customer_id: UUID, service_id: UUID,
        inputs: dict[str, str],
    ) -> BillInquiry:
        if not self.gateway.configured:
            raise IntegrationUnavailableError("Configure a biller adapter before creating inquiries")
        async with session.begin():
            service = await self.catalog.get_active_service(session, service_id)
            fields = await self.catalog.validate_input_fields(session, service_id, inputs)
        # The network call is deliberately outside the database transaction.
        try:
            result = await asyncio.wait_for(
                self.gateway.inquire(
                    biller_code=service.biller_code,
                    service_code=service.service_code,
                    inputs=inputs,
                ),
                timeout=self.timeout_seconds,
            )
        except (asyncio.TimeoutError, TimeoutError) as exc:
            raise IntegrationUnavailableError("Biller inquiry timed out") from exc
        try:
            amount = money(result.bill_amount)
        except (ValueError, ArithmeticError) as exc:
            raise ValidationError("Biller returned an invalid bill amount") from exc
        if amount <= 0 or amount < service.min_amount or amount > service.max_amount:
            raise ValidationError("The bill amount is outside the configured service limits")
        async with session.begin():
            inquiry = BillInquiry(
                customer_id=customer_id, service_id=service_id,
                reference=f"INQ-{new_id().hex[:20].upper()}",
                bill_amount=amount, biller_response=result.response_payload,
            )
            session.add(inquiry)
            await session.flush()
            for field in fields:
                if field.name in inputs:
                    session.add(BillInquiryInput(
                        inquiry_id=inquiry.inquiry_id, field_id=field.field_id,
                        input_value=inputs[field.name],
                    ))
            await session.flush()
            return inquiry

    async def pay_from_inquiry(
        self, session: AsyncSession, *, inquiry_id: UUID, wallet_id: UUID,
        idempotency_key: str, agent_id: UUID | None = None,
    ) -> Payment:
        idempotency_key = idempotency_key.strip()
        if not idempotency_key:
            raise ValidationError("Idempotency-Key must not be empty")
        if len(idempotency_key) > 200:
            raise ValidationError("Idempotency-Key must not exceed 200 characters")

        # Step 1: create payment and reserve funds atomically, then commit before I/O.
        # The inquiry row lock serializes attempts that use different idempotency keys
        # for the same inquiry. The unique idempotency constraint handles requests that
        # race across different inquiries; the IntegrityError recovery checks that the
        # key belongs to the same request before returning the original payment.
        try:
            async with session.begin():
                duplicate = await self._find_idempotent_payment(
                    session, idempotency_key=idempotency_key, inquiry_id=inquiry_id,
                    wallet_id=wallet_id, agent_id=agent_id,
                )
                if duplicate is not None:
                    return duplicate

                inquiry_result = await session.execute(
                    select(BillInquiry)
                    .where(BillInquiry.inquiry_id == inquiry_id)
                    .with_for_update()
                )
                inquiry = inquiry_result.scalar_one_or_none()
                if inquiry is None:
                    raise NotFoundError("Bill inquiry was not found")

                # Recheck after taking the inquiry lock. Another identical request may
                # have committed while this request was waiting for the row lock.
                duplicate = await self._find_idempotent_payment(
                    session, idempotency_key=idempotency_key, inquiry_id=inquiry_id,
                    wallet_id=wallet_id, agent_id=agent_id,
                )
                if duplicate is not None:
                    return duplicate
                if not self.gateway.configured:
                    raise IntegrationUnavailableError(
                        "Configure a biller adapter before accepting payments"
                    )
                if inquiry.payment_id is not None:
                    raise ConflictError("This bill inquiry has already been used for a payment")

                service = await self.catalog.get_active_service(session, inquiry.service_id)
                fee = await self.fees.calculate(
                    session, fee_rule_id=service.fee_rule_id, amount=inquiry.bill_amount
                )
                fee = money(fee)
                total = money(inquiry.bill_amount + fee)
                payment_id = new_id()
                payment = Payment(
                    payment_id=payment_id,
                    customer_id=inquiry.customer_id,
                    agent_id=agent_id,
                    wallet_id=wallet_id,
                    service_id=inquiry.service_id,
                    reference=f"PAY-{payment_id.hex[:20].upper()}",
                    idempotency_key=idempotency_key,
                    amount=inquiry.bill_amount,
                    fee=fee,
                    total_amount=total,
                    status=PaymentStatus.INITIATED.value,
                )
                session.add(payment)
                await session.flush()
                inquiry.payment_id = payment_id

                try:
                    await self.wallets.place_hold(
                        session, wallet_id=wallet_id, payment_id=payment_id,
                        amount=total, reason=f"Bill payment {payment.reference}",
                    )
                except InsufficientFundsError:
                    transition_payment(payment, PaymentStatus.REJECTED)
                    await self.audit.record(
                        session, action="PAYMENT_REJECTED", entity_type="Payment",
                        entity_reference=payment.reference, performed_by="system",
                        reason="Insufficient available wallet balance",
                    )
                    await session.flush()
                else:
                    transition_payment(payment, PaymentStatus.FUNDS_HELD)
                    transition_payment(payment, PaymentStatus.SENT_TO_BILLER)

                    input_result = await session.execute(
                        select(BillInquiryInput).where(BillInquiryInput.inquiry_id == inquiry_id)
                    )
                    saved_inputs = list(input_result.scalars().all())
                    # The provider adapter receives saved inquiry inputs, not client-supplied
                    # data from the payment request.
                    field_names = await self.catalog.get_input_names(
                        session, [saved.field_id for saved in saved_inputs]
                    )
                    inputs = {
                        field_names[saved.field_id]: saved.input_value
                        for saved in saved_inputs if saved.field_id in field_names
                    }
                    attempt = PaymentAttempt(
                        payment_id=payment_id, attempt_number=1,
                        request_payload=json.dumps({
                            "reference": payment.reference, "amount": str(total),
                        }),
                        status="Sent",
                    )
                    session.add(attempt)
                    await self.audit.record(
                        session, action="PAYMENT_HOLD_CREATED", entity_type="Payment",
                        entity_reference=payment.reference, performed_by="system",
                        reason="Funds reserved before biller request",
                    )

                await session.flush()
        except IntegrityError:
            # A concurrent request may have inserted the same idempotency key after
            # our first read. The failed transaction has rolled back at this point.
            async with session.begin():
                duplicate = await self._find_idempotent_payment(
                    session, idempotency_key=idempotency_key, inquiry_id=inquiry_id,
                    wallet_id=wallet_id, agent_id=agent_id,
                )
                if duplicate is not None:
                    return duplicate
            raise

        if payment.status == PaymentStatus.REJECTED.value:
            return payment

        # Step 2: call the provider without holding a database transaction open.
        try:
            result = await asyncio.wait_for(
                self.gateway.pay(
                    biller_code=service.biller_code, service_code=service.service_code,
                    reference=payment.reference, amount=total, inputs=inputs,
                ),
                timeout=self.timeout_seconds,
            )
        except (asyncio.TimeoutError, TimeoutError) as exc:
            result = PaymentResult(
                outcome="unknown", response_code="TIMEOUT",
                response_payload=json.dumps({"error": type(exc).__name__}),
            )
        except Exception as exc:
            # Once a request may have reached the provider, an unexpected transport
            # or adapter error is an Unknown outcome; never release the hold blindly.
            result = PaymentResult(
                outcome="unknown", response_code="PROVIDER_ERROR",
                response_payload=json.dumps({"error": type(exc).__name__}),
            )

        if result.outcome not in {"success", "refused", "unknown"}:
            result = PaymentResult(
                outcome="unknown", response_code="INVALID_PROVIDER_RESULT",
                response_payload="Provider returned an unsupported outcome",
            )

        # Step 3: finalize wallet and payment state atomically.
        async with session.begin():
            locked_result = await session.execute(
                select(Payment).where(Payment.payment_id == payment.payment_id).with_for_update()
            )
            current = locked_result.scalar_one()
            attempt_result = await session.execute(
                select(PaymentAttempt).where(
                    PaymentAttempt.payment_id == current.payment_id,
                    PaymentAttempt.attempt_number == 1,
                ).with_for_update()
            )
            payment_attempt = attempt_result.scalar_one()
            payment_attempt.response_code = result.response_code
            payment_attempt.response_payload = result.response_payload
            payment_attempt.status = result.outcome.capitalize()

            if current.status == PaymentStatus.SENT_TO_BILLER.value:
                if result.outcome == "success":
                    await self.wallets.capture_hold(session, payment_id=current.payment_id)
                    transition_payment(current, PaymentStatus.COMPLETED)
                    current.completed_at = datetime.now(timezone.utc)
                    await self.audit.record(
                        session, action="PAYMENT_COMPLETED", entity_type="Payment",
                        entity_reference=current.reference, performed_by="system",
                        reason="Biller confirmed payment",
                    )
                elif result.outcome == "refused":
                    await self.wallets.release_hold(session, payment_id=current.payment_id)
                    transition_payment(current, PaymentStatus.FAILED)
                    await self.audit.record(
                        session, action="PAYMENT_FAILED", entity_type="Payment",
                        entity_reference=current.reference, performed_by="system",
                        reason=f"Biller refused payment: {result.response_code}",
                    )
                else:
                    transition_payment(current, PaymentStatus.UNKNOWN)
                    await self.audit.record(
                        session, action="PAYMENT_UNKNOWN", entity_type="Payment",
                        entity_reference=current.reference, performed_by="system",
                        reason="Biller outcome is not known; funds remain held",
                    )
            await session.flush()
            return current
