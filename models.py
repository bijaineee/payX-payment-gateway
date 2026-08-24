from datetime import datetime

from sqlalchemy import Column, Integer, String, Float, DateTime

from database import Base


class Payment(Base):

    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)

    transaction_id = Column(
        String,
        unique=True,
        index=True,
        nullable=False
    )

    customer_id = Column(
        String,
        nullable=False
    )

    amount = Column(
        Float,
        nullable=False
    )

    currency = Column(
        String,
        default="INR",
        nullable=False
    )

    method = Column(
        String,
        nullable=False
    )

    status = Column(
        String,
        nullable=False
    )

    idempotency_key = Column(
        String,
        unique=True,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )