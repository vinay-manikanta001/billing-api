from pydantic import BaseModel,ConfigDict
from datetime import datetime
from decimal import Decimal

class InvoiceResponseSchema(BaseModel):

    model_config = ConfigDict(
        from_attributes=True
    )

    id: int
    invoice_number:str
    subscription_id: int
    invoice_date: datetime
    due_date: datetime
    amount: Decimal
    tax_amount: Decimal
    total_amount: Decimal
    status: str