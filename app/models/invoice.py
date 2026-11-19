from app.database.base import Base
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import String, Numeric, DateTime, ForeignKey
from datetime import datetime,timezone
from decimal import Decimal



class Invoice(Base):
    __tablename__ = "invoices"

    id:Mapped[int] = mapped_column(primary_key=True)
    invoice_number:Mapped[str] = mapped_column(String(30),unique=True,nullable=False)
    subscription_id:Mapped[int] = mapped_column(ForeignKey("subscriptions.id"),nullable=False)
    invoice_date:Mapped[datetime] = mapped_column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc),nullable=False)
    due_date:Mapped[datetime] = mapped_column(DateTime(timezone=True),nullable=False)
    amount:Mapped[Decimal] = mapped_column(Numeric(10,2),nullable=False)
    tax_amount:Mapped[Decimal] = mapped_column(Numeric(10,2),nullable=False)
    total_amount:Mapped[Decimal] = mapped_column(Numeric(10,2),nullable=False)
    status:Mapped[str] = mapped_column(String(30),nullable=False)
    created_at:Mapped[datetime] = mapped_column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc),nullable=False)

    subscription:Mapped["Subscription"] = relationship(
        back_populates="invoices"
    )

    payments:Mapped[list["Payment"]] = relationship(
        back_populates="invoice"
    )
