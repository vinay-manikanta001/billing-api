from sqlalchemy import ForeignKey,DateTime,Boolean,String,Numeric
from decimal import Decimal
from app.database.base import Base
from sqlalchemy.orm import Mapped,mapped_column,relationship
from datetime import datetime,timezone
from enum import Enum

class SubscriptionStatus(str,Enum):
    ACTIVE = "ACTIVE"
    PAST_DUE = "PAST_DUE"
    EXPIRED = "EXPIRED"


class Subscription(Base):
    __tablename__ = "subscriptions"

    id:Mapped[int] = mapped_column(primary_key=True)
    user_id:Mapped[int] = mapped_column(ForeignKey("users.id"),nullable= False)
    plan_id:Mapped[int] = mapped_column(ForeignKey("plans.id"),nullable=False)
    start_date:Mapped[datetime] = mapped_column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc),nullable=False)
    end_date:Mapped[datetime] = mapped_column(DateTime(timezone=True),nullable=False)
    status :Mapped[str] = mapped_column(String(20),nullable=False)
    auto_renew:Mapped[bool] = mapped_column(Boolean,default=False,nullable=False)
    price_at_purchase:Mapped[Decimal] = mapped_column(Numeric(10,2),nullable=False)
    created_at:Mapped[datetime]= mapped_column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc),nullable=False)
    cancelled_at:Mapped[datetime | None]=mapped_column(DateTime(timezone=True),nullable=True)
    grace_period_end:Mapped[datetime | None] = mapped_column(DateTime(timezone=True),nullable=True)

    user:Mapped["User"] = relationship(
        back_populates="subscriptions"
    )

    plan:Mapped["Plan"] = relationship(
        back_populates="subscriptions"
    )

    invoices:Mapped[list["Invoice"]] = relationship(
        back_populates="subscription"
    )