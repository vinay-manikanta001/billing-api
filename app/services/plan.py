from fastapi import HTTPException,status
from app.schemas.plan import PlanCreateSchema,PlanUpdateSchema
from sqlalchemy.orm import Session
from app.models.plan import Plan


def create_plan(db,plan_data:PlanCreateSchema):

    existing_plan = db.query(Plan).filter(Plan.plan_name == plan_data.plan_name).first()

    if existing_plan:
        raise HTTPException(
            status_code=409,
            detail="Plan already exists"
        )

    new_plan = Plan(
        plan_name = plan_data.plan_name,
        description = plan_data.description,
        price = plan_data.price,
        duration = plan_data.duration
    )

    db.add(new_plan)
    db.commit()
    db.refresh(new_plan)

    return new_plan

def get_all_active_plans(db:Session):
    return db.query(Plan).filter(Plan.is_active.is_(True)).all()

def get_plan_by_id(db:Session,plan_id:int):
    plan = db.query(Plan).filter(Plan.id == plan_id ).first()

    if not plan:
        raise HTTPException(
            status_code=404,
            detail="Plan not found"
        )

    return plan

def update_plan(db:Session,plan_id:int,plan_data:PlanUpdateSchema):

    plan = db.query(Plan).filter(Plan.id == plan_id).first()

    if not plan:
        raise HTTPException(
            status_code=404,
            detail="Plan not found"
        )

    plan.plan_name = plan_data.plan_name
    plan.description = plan_data.description
    plan.price = plan_data.price
    plan.duration  = plan_data.duration

    db.commit()
    db.refresh(plan)

    return plan

def deactivate_plan(db:Session,plan_id:int):

    plan = db.query(Plan).filter(Plan.id == plan_id).first()

    if not plan:
        raise HTTPException(
            status_code=404,
            detail="Plan not found"
        )

    plan.is_active = False
    db.commit()
    db.refresh(plan)
    return plan