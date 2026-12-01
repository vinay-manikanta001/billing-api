from pydantic import BaseModel,ConfigDict
from datetime import datetime
from decimal import Decimal

class PurchaseSubscriptionSchema(BaseModel):
    plan_id : int


class SubscriptionResponseSchema(BaseModel):

    model_config = ConfigDict(
        from_attributes=True
    )

    id:int
    user_id:int
    plan_id:int
    start_date:datetime
    end_date:datetime
    status:str
    auto_renew:bool
    price_at_purchase:Decimal
    created_at:datetime

class ChangeSubscriptionResponseSchema(BaseModel):

    message:str
    change_type :str
    price_difference:Decimal
    subscription : SubscriptionResponseSchema

class CancelSubscriptionResponseSchema(BaseModel):

    message:str
    status:str
    auto_renew:bool
    cancelled_at:datetime | None

class UpdateAutoRenewRequestSchema(BaseModel):
    auto_renew:bool

class UpdateAutoRenewResponseSchema(BaseModel):
    message: str
    auto_renew: bool
