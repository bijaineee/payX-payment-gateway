from fastapi import FastAPI

from database import Base, engine
from app.routes.payments import router as payment_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="payX Payment Gateway",
    description="Payment processing API for UPI, cards and net banking",
    version="1.0.0"
)


app.include_router(payment_router)


@app.get("/")
def home():

    return {
        "message": "Welcome to payX Payment Gateway"
    }