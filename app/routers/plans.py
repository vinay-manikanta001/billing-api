from fastapi import APIRouter,status,Depends
from app.schemas.plan import PlanCreateSchema,PlanResponseSchema,PlanUpdateSchema
from sqlalchemy.orm import Session
from app.database.sessions import get_db
from app.dependencies.auth import get_current_user,get_current_admin
from app.services.plan import create_plan as create_plan_service,get_all_active_plans as get_all_active_plans_service,get_plan_by_id as get_plan_by_id_service, update_plan as update_plan_service,deactivate_plan as deactivate_plan_service
from app.models.user import User



router  = APIRouter(
            prefix="/plans",
            tags = ['plans']
           )

@router.post("/",response_model=PlanResponseSchema,status_code=status.HTTP_201_CREATED)
def create_new_plan(plan_data:PlanCreateSchema,db:Session = Depends(get_db),current_admin:User = Depends(get_current_admin)):
    new_plan = create_plan_service(db,plan_data)

    return new_plan

@router.get("/",response_model=list[PlanResponseSchema],status_code=status.HTTP_200_OK)
def get_plans(current_user:User = Depends(get_current_user),db:Session = Depends(get_db)):

    all_plans = get_all_active_plans_service(db)

    return all_plans

@router.get("/{plan_id}",response_model=PlanResponseSchema,status_code=status.HTTP_200_OK)
def get_plan(plan_id:int,current_user : User = Depends(get_current_user),db:Session = Depends(get_db)):
    plan = get_plan_by_id_service(db,plan_id)

    return plan

@router.put("/{plan_id}",response_model=PlanResponseSchema,status_code=status.HTTP_200_OK)
def update_plan(plan_id:int,plan_data:PlanUpdateSchema,db:Session = Depends(get_db),current_admin:User = Depends(get_current_admin)):

    updated_plan = update_plan_service(db,plan_id,plan_data)

    return updated_plan

@router.patch("/{plan_id}/deactivate",response_model=PlanResponseSchema,status_code=status.HTTP_200_OK)
def deactivate_plan(plan_id:int,current_admin:User = Depends(get_current_admin),db:Session = Depends(get_db),):

    deactivated_plan = deactivate_plan_service(db,plan_id)

    return deactivated_plan






