from uuid import uuid4

from sqlalchemy.orm import Session

from models import Payment
from schemas import PaymentCreate


def create_payment(
    db: Session,
    payment_data: PaymentCreate,
    idempotency_key: str
):

    # Check if this request was already processed
    existing_payment = (
        db.query(Payment)
        .filter(
            Payment.idempotency_key == idempotency_key
        )
        .first()
    )

    if existing_payment:
        return existing_payment

    # Generate unique transaction ID
    transaction_id = "TXN-" + str(uuid4())[:8].upper()

    # Simulate payment processing
    status = "SUCCESS"

    payment = Payment(
        transaction_id=transaction_id,
        customer_id=payment_data.customer_id,
        amount=payment_data.amount,
        currency=payment_data.currency,
        method=payment_data.method,
        status=status,
        idempotency_key=idempotency_key
    )

    db.add(payment)
    db.commit()
    db.refresh(payment)

    return payment