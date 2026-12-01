from app.services.invoice import create_invoice
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.user import User
from app.models.subscription import Subscription
from app.models.plan import Plan
from datetime import datetime,timedelta,timezone
from app.models.subscription import SubscriptionStatus
from app.services.invoice_pdf import generate_invoice_pdf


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
        db.flush()
        invoice = create_invoice(db,new_subscription)
        db.commit()
        db.refresh(new_subscription)

    except Exception:
        db.rollback()
        raise

    try:
        generate_invoice_pdf(invoice)

    except Exception as e:
        print(f"Invoice pdf generation failed : {e}")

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

def cancel_subscription(db:Session,current_user:User):

    existing_subscription = db.query(Subscription).filter(
        Subscription.user_id == current_user.id,
        Subscription.status ==  "ACTIVE"
    ).first()

    if not existing_subscription:
        raise HTTPException(
            status_code=404,
            detail="Active subscription not found"
        )

    if existing_subscription.cancelled_at is not None:
        raise HTTPException(
            status_code=400,
            detail="Subscription is already cancelled."
        )

    existing_subscription.auto_renew = False
    existing_subscription.cancelled_at = datetime.now(timezone.utc)

    try:
        db.commit()
        db.refresh(existing_subscription)
    except Exception:
        db.rollback()
        raise

    return {
        "message": "Subscription cancelled successfully",
        "status": existing_subscription.status,
        "auto_renew": existing_subscription.auto_renew,
        "cancelled_at": existing_subscription.cancelled_at
    }

def update_auto_renew(db:Session,auto_renew:bool,current_user:User):
    existing_subscription = db.query(Subscription).filter(
        Subscription.user_id == current_user.id,
        Subscription.status == "ACTIVE"
    ).first()

    if not existing_subscription:
        raise HTTPException(
            status_code=404,
            detail="Active subscription not found"
        )

    if existing_subscription.cancelled_at is not None:
        raise HTTPException(
            status_code=400,
            detail="Subscription is already cancelled"
        )

    current_datetime = datetime.now(timezone.utc)
    expire_date = existing_subscription.end_date

    if current_datetime >= expire_date:
        raise HTTPException(
            status_code=400,
            detail="Subscription already expired"
        )

    existing_subscription.auto_renew = auto_renew

    if auto_renew is True:
        message = "Auto-renew Enabled successfully"

    else:
        message = "Auto-renew Disabled successfully"

    try:
        db.commit()
        db.refresh(existing_subscription)
    except Exception:
        db.rollback()
        raise

    return {
        "message":message,
        "auto_renew": existing_subscription.auto_renew,
    }

def expire_subscriptions(db:Session):
    current_date = datetime.now(timezone.utc)

    expired_count = 0
    past_due_count = 0

    try:
        active_subscriptions = db.query(Subscription).filter(
            Subscription.status == SubscriptionStatus.ACTIVE
        ).all()

        past_due_subscriptions = db.query(Subscription).filter(
            Subscription.status == SubscriptionStatus.PAST_DUE
        ).all()

        for subscription in active_subscriptions:
            if subscription.end_date <= current_date:
                if subscription.auto_renew is False:
                    subscription.status = SubscriptionStatus.EXPIRED
                    expired_count +=1

                elif subscription.auto_renew is True:
                    subscription.status = SubscriptionStatus.PAST_DUE
                    past_due_count += 1
                    subscription.grace_period_end = subscription.end_date + timedelta(days=3)


        for subscription in past_due_subscriptions:
            if subscription.grace_period_end is not None:
                if subscription.grace_period_end <= current_date:
                    subscription.status = SubscriptionStatus.EXPIRED
                    expired_count += 1


        db.commit()

    except Exception:
        db.rollback()
        raise

    return {
        "message": "Subscription expiry check completed",
        "expired_count": expired_count,
        "past_due_count": past_due_count
    }

def get_eligible_subscriptions(db:Session):

    current_date = datetime.now(timezone.utc)

    eligible_subscriptions = db.query(Subscription).filter(
        Subscription.auto_renew == True,
        Subscription.status == SubscriptionStatus.ACTIVE,
        Subscription.end_date <= current_date,
        Subscription.cancelled_at == None

    ).all()

    return eligible_subscriptions

def process_subscription_renewals(db:Session):

    eligible_subscriptions = get_eligible_subscriptions(db)

    for subscription in eligible_subscriptions:
        existing_plan = db.query(Plan).filter(
            Plan.id == subscription.plan_id
        ).first()

        if existing_plan is None:
            continue


        new_end_date = subscription.end_date + timedelta(days=existing_plan.duration)









