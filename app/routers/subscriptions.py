from fastapi import APIRouter,Depends,status
from sqlalchemy.orm import Session
from app.database.sessions import get_db
from app.dependencies.auth import get_current_user
from app.models.user import  User
from app.services.subscription import purchase_subscription as purchase_subscription_service,change_subscription_plan as change_subscription_plan_service,cancel_subscription as cancel_subscription_service,update_auto_renew as update_auto_renew_service
from app.schemas.subscription import PurchaseSubscriptionSchema,SubscriptionResponseSchema,ChangeSubscriptionResponseSchema,CancelSubscriptionResponseSchema,UpdateAutoRenewResponseSchema,UpdateAutoRenewRequestSchema

router = APIRouter(
    prefix="/subscriptions",
    tags= ["subscriptions"]
)

@router.post('/',
             response_model=SubscriptionResponseSchema,
             status_code=status.HTTP_200_OK
             )
def purchase_subscription(plan_data:PurchaseSubscriptionSchema,db:Session = Depends(get_db),current_user : User = Depends(get_current_user) ):

    new_subscription = purchase_subscription_service(db,plan_data.plan_id,current_user)

    return new_subscription

@router.put("/change-plan",
             response_model=ChangeSubscriptionResponseSchema,
             status_code=status.HTTP_200_OK)
def change_subscription(plan_data : PurchaseSubscriptionSchema,db:Session = Depends(get_db),current_user:User = Depends(get_current_user)):

    new_subscription = change_subscription_plan_service(db,plan_data.plan_id,current_user)

    return new_subscription

@router.post("/cancel-subscription",response_model=CancelSubscriptionResponseSchema,status_code=status.HTTP_200_OK)
def cancel_subscription (db:Session = Depends(get_db),current_user:User = Depends(get_current_user)):

    cancel = cancel_subscription_service(db,current_user)

    return cancel


@router.patch("/auto-renew", response_model=UpdateAutoRenewResponseSchema, status_code=status.HTTP_200_OK)
def update_auto_renew(renew_data: UpdateAutoRenewRequestSchema, db: Session = Depends(get_db),
                      current_user: User = Depends(get_current_user)):
    update = update_auto_renew_service(db, renew_data.auto_renew, current_user)

    return update
