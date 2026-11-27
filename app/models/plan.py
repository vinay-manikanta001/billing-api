from app.database.base import Base
from sqlalchemy import String,DateTime,Boolean,Text,Numeric,Integer
from sqlalchemy.orm import mapped_column,Mapped,relationship
from datetime import datetime,timezone
from decimal import Decimal



class Plan(Base):
    __tablename__ = "plans"

    id:Mapped[int] = mapped_column(primary_key=True)
    plan_name:Mapped[str] = mapped_column(String(100),unique=True, nullable=False)
    description:Mapped[str | None] = mapped_column(Text,nullable=True)
    price:Mapped[Decimal] = mapped_column(Numeric(10,2),nullable=False)
    duration:Mapped[int] = mapped_column(Integer,nullable=False)
    is_active:Mapped[bool] = mapped_column(Boolean,default=True,nullable=False)
    created_at:Mapped[datetime] = mapped_column(DateTime(timezone=True),default =lambda: datetime.now(timezone.utc), nullable=False)
    updated_at:Mapped[datetime] = mapped_column(DateTime(timezone=True),default=lambda:datetime.now(timezone.utc),onupdate=lambda:datetime.now(timezone.utc),nullable=False)

    subscriptions:Mapped[list["Subscription"]] = relationship(
        back_populates="plan"
    )
