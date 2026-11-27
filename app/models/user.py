from app.database.base import Base
from sqlalchemy import String,DateTime,Boolean
from sqlalchemy.orm import mapped_column,Mapped,relationship
from datetime import datetime,timezone



class User(Base):
    __tablename__ = "users"

    id:Mapped[int] = mapped_column(primary_key=True)
    name:Mapped[str] = mapped_column(String(100),nullable=False)
    email:Mapped[str] = mapped_column(String(255),unique=True,nullable=False)
    role:Mapped[str] = mapped_column(String(20),default="user",server_default="user",nullable=False)
    hashed_password:Mapped[str] = mapped_column(String(255),nullable=False)
    created_at:Mapped[datetime] = mapped_column(DateTime(timezone=True),default=lambda: datetime.now(timezone.utc),nullable=False)
    is_active:Mapped[bool] = mapped_column(Boolean,default=True,nullable=False)
    is_verified:Mapped[bool] = mapped_column(Boolean,default=False,nullable = False)
    password_reset_at:Mapped[datetime] = mapped_column(DateTime(timezone=True),default=None,nullable=True)

    subscriptions:Mapped[list["Subscription"]] = relationship(
        back_populates="user"
    )
