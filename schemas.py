from typing import Literal

from pydantic import BaseModel, Field


class PaymentCreate(BaseModel):

    customer_id: str = Field(
        min_length=1
    )

    amount: float = Field(
        gt=0
    )

    currency: str = "INR"

    method: Literal[
        "UPI",
        "CREDIT_CARD",
        "DEBIT_CARD",
        "NET_BANKING"
    ]


class PaymentResponse(BaseModel):

    transaction_id: str
    customer_id: str
    amount: float
    currency: str
    method: str
    status: str

    class Config:
        from_attributes = True