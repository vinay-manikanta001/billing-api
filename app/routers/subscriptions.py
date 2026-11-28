
from fastapi import APIRouter,Depends,status
from sqlalchemy.orm import Session
from app.database.sessions import get_db
from app.dependencies.auth import get_current_user
from app.models.user import  User
from app.services.subscription import purchase_subscription as purchase_subscription_service
from app.schemas.subscription import PurchaseSubscriptionSchema,SubscriptionResponseSchema

router = APIRouter(
    prefix="/subscriptions",
    tags= ["subscriptions"]
)

@router.post('/',
             response_model=SubscriptionResponseSchema,
             status_code=status.HTTP_201_CREATED
             )
def purchase_subscription(plan_data:PurchaseSubscriptionSchema,db:Session = Depends(get_db),current_user : User = Depends(get_current_user) ):

    new_subscription = purchase_subscription_service(db,plan_data.plan_id,current_user)

    return new_subscription