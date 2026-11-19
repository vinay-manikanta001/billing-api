from sqlalchemy.orm import Mapped,mapped_column,relationship
from app.database.base import Base
from sqlalchemy import ForeignKey,DateTime,String,Numeric
from decimal import Decimal
from datetime import datetime,timezone

class Payment(Base):
    __tablename__ = "payments"

    id:Mapped[int] = mapped_column(primary_key=True)
    invoice_id:Mapped[int] = mapped_column(ForeignKey("invoices.id"),nullable=False)
    transaction_id:Mapped[str] = mapped_column(String(30),unique=True,nullable=False)
    amount:Mapped[Decimal] = mapped_column(Numeric(10,2),nullable=False)
    status:Mapped[str] = mapped_column(String(20),nullable=False)
    payment_date:Mapped[datetime] =  mapped_column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc),nullable=False)
    payment_method:Mapped[str] = mapped_column(String(20),nullable=False)
    created_at:Mapped[datetime] =  mapped_column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc),nullable=False)

    invoice:Mapped["Invoice"] = relationship(
        back_populates="payments"
    )
