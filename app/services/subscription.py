
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.user import User
from app.models.subscription import Subscription
from app.models.plan import Plan
from datetime import datetime,timedelta,timezone



def purchase_subscription(db:Session,plan_id : int,current_user:User):

    existing_plan = db.query(Plan).filter(Plan.id == plan_id).first()

    if not existing_plan:
        raise HTTPException(
            status_code=404,
            detail="Plan not found"
        )

    if not existing_plan.is_active:
        raise HTTPException(
            status_code=400,
            detail = "This Plan is Currently Inactive"
        )

    existing_subscription = db.query(Subscription).filter(
        Subscription.user_id == current_user.id,
        Subscription.status == "ACTIVE"
    ).first()

    if existing_subscription:
        raise HTTPException(
            status_code=400,
            detail="You already have an active subscription"
        )

    start_date = datetime.now(timezone.utc)
    end_date = start_date + timedelta(days = existing_plan.duration)

    new_subscription = Subscription(
        user_id = current_user.id,
        plan_id = existing_plan.id,
        start_date = start_date,
        end_date  = end_date,
        status = "ACTIVE",
        price_at_purchase = existing_plan.price

    )

    try:
        db.add(new_subscription)
        db.commit()
        db.refresh(new_subscription)

    except Exception:
        db.rollback()
        raise

    return new_subscription


def change_subscription_plan(db:Session,new_plan_id:int,current_user:User):

    existing_subscription = db.query(Subscription).filter(Subscription.user_id == current_user.id,
                                                          Subscription.status == "ACTIVE").first()

    if not existing_subscription:
        raise HTTPException(
            status_code=404,
            detail=
            "ACTIVE subscription not found"
        )

    new_plan = db.query(Plan).filter(
        Plan.id == new_plan_id
    ).first()

    if not new_plan:
        raise HTTPException(
            status_code=404,
            detail = "Plan not found"
        )

    if not new_plan.is_active:
        raise HTTPException(
            status_code=400,
            detail = "This plan is Currently Inactive"
        )

    if existing_subscription.plan_id == new_plan.id :
        raise HTTPException(
            status_code=400,
            detail = "You are already subscribed to this plan"
        )

    current_plan = db.query(Plan).filter(
        Plan.id == existing_subscription.plan_id
    ).first()

    if not current_plan:
        raise HTTPException(
            status_code=404,
            detail = "Current Plan not found"
        )

    price_difference = new_plan.price - current_plan.price

    if new_plan.price > current_plan.price:
        change_type = "UPGRADE"

    elif new_plan.price < current_plan.price:
        change_type = "DOWNGRADE"

    else:
        raise HTTPException(
            status_code=400,
            detail="New plan price must be different"
        )

    existing_subscription.plan_id = new_plan.id
    existing_subscription.price_at_purchase = new_plan.price

    if change_type == "UPGRADE":
        message = "Subscription upgraded successfully"

    else:
        message = "Subscription downgraded successfully"

    try:
        db.commit()
        db.refresh(existing_subscription)

    except Exception:
        db.rollback()
        raise


    return {
        "message":message,
        "change_type":change_type,
        "price_difference":price_difference,
        "subscription":existing_subscription
    }
