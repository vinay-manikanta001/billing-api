from app.models.subscription import Subscription
from sqlalchemy.orm import Session
from app.models.invoice import Invoice
from datetime import datetime,timezone,timedelta
from decimal import Decimal

def create_invoice(db:Session,subscription:Subscription):
    amount = subscription.price_at_purchase
    tax_rate = Decimal("0.18")
    tax_amount  = amount * tax_rate
    total_amount = amount+tax_amount

    invoice_number = f"INV-{datetime.now(timezone.utc):%Y%m%d%H%M%S}-{subscription.id}"
    due_date = datetime.now(timezone.utc)+timedelta(days=7)
    status = "PENDING"

    invoice = Invoice(
        invoice_number  = invoice_number,
        subscription_id = subscription.id,
        due_date = due_date,
        amount = amount,
        tax_amount = tax_amount,
        total_amount = total_amount,
        status = status

    )

    db.add(invoice)

    return invoice

