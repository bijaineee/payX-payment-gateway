from fastapi import (
    APIRouter,
    Depends,
    Header,
    HTTPException,
    status
)

from sqlalchemy.orm import Session

from database import get_db
from models import Payment
from schemas import PaymentCreate, PaymentResponse
from app.services.payment_service import create_payment


router = APIRouter(
    prefix="/api/payments",
    tags=["Payments"]
)


@router.post(
    "",
    response_model=PaymentResponse,
    status_code=status.HTTP_201_CREATED
)
def make_payment(
    payment: PaymentCreate,
    idempotency_key: str = Header(...),
    db: Session = Depends(get_db)
):

    return create_payment(
        db,
        payment,
        idempotency_key
    )


@router.get(
    "/{transaction_id}",
    response_model=PaymentResponse
)
@router.post(
    "/{transaction_id}/refund",
    response_model=PaymentResponse
)
def refund_payment(
    transaction_id: str,
    db: Session = Depends(get_db)
):

    payment = (
        db.query(Payment)
        .filter(
            Payment.transaction_id == transaction_id
        )
        .first()
    )

    if not payment:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    if payment.status != "SUCCESS":
        raise HTTPException(
            status_code=400,
            detail="Only successful payments can be refunded"
        )

    payment.status = "REFUNDED"

    db.commit()
    db.refresh(payment)

    return payment
def get_payment(
    transaction_id: str,
    db: Session = Depends(get_db)
):

    payment = (
        db.query(Payment)
        .filter(
            Payment.transaction_id == transaction_id
        )
        .first()
    )

    if not payment:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    return payment