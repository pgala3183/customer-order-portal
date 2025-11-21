from langchain.tools import tool
import stripe
import os
from dotenv import load_dotenv

load_dotenv()

stripe.api_key = os.getenv("STRIPE_API_KEY")

@tool
def process_payment(amount: float, currency: str = "usd", source: str = "tok_visa") -> dict:
    """
    Processes a payment using Stripe.
    Amount should be in dollars (will be converted to cents).
    """
    try:
        charge = stripe.Charge.create(
            amount=int(amount * 100),
            currency=currency,
            source=source,
            description="Order payment"
        )
        return {"status": "success", "charge_id": charge.id}
    except Exception as e:
        return {"status": "failed", "error": str(e)}

@tool
def refund_payment(charge_id: str, amount: float = None) -> dict:
    """
    Refunds a payment.
    If amount is not specified, full refund is issued.
    """
    try:
        if amount:
            refund = stripe.Refund.create(charge=charge_id, amount=int(amount * 100))
        else:
            refund = stripe.Refund.create(charge=charge_id)
        return {"status": "success", "refund_id": refund.id}
    except Exception as e:
        return {"status": "failed", "error": str(e)}
