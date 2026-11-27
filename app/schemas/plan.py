from pydantic import BaseModel , Field , ConfigDict
from decimal import Decimal
from datetime import datetime

class PlanCreateSchema(BaseModel):
    plan_name:str = Field(min_length=2,max_length=100)
    description:str | None = Field(default=None,max_length=500)
    price:Decimal = Field(ge=0)
    duration:int = Field(gt=0)

class PlanUpdateSchema(BaseModel):
    plan_name:str | None = Field(default=None,min_length=2,max_length=100)
    description:str | None = Field(default=None,max_length=500)
    price:Decimal | None = Field(default=None,ge=0)
    duration:int | None = Field(default=None,gt=0)

class PlanResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id:int
    plan_name:str
    description:str | None
    price:Decimal
    duration:int
    is_active:bool
    created_at:datetime
    updated_at:datetime