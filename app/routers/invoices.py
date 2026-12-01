from app.models import Subscription
from app.schemas.invoice import InvoiceResponseSchema
from fastapi import APIRouter,Depends,HTTPException,status
from app.models.user import User
from app.dependencies.auth import get_current_user,get_db
from sqlalchemy.orm import Session
from app.models.invoice import Invoice


router = APIRouter(
    prefix="/invoices",
    tags=["invoices"]
)

@router.get("/{invoice_id}",response_model=InvoiceResponseSchema,status_code=status.HTTP_200_OK)
def get_invoice_by_id(invoice_id : int,db:Session = Depends(get_db),current_user:User = Depends(get_current_user)):

    invoice = db.query(Invoice).filter(Invoice.id == invoice_id ).first()

    if not invoice:
        raise HTTPException(
            status_code=404,
            detail = "Invoice not found"
        )

    if invoice.subscription.user_id != current_user.id:
        raise HTTPException(
            status_code=404,
            detail = "Invoice not found"
        )

    return invoice

@router.get("/",response_model=list[InvoiceResponseSchema],status_code=status.HTTP_200_OK)
def get_my_invoices(db:Session=Depends(get_db),current_user:User = Depends(get_current_user)):

    subscriptions = db.query(Subscription).filter(Subscription.user_id == current_user.id).all()

    invoices = []

    for subscription in subscriptions:
        invoices.extend(subscription.invoices)

    return invoices




