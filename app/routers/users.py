from fastapi import APIRouter,Depends
from app.schemas.user import UserResponseSchema
from app.models.user import User
from app.dependencies.auth import get_current_user

router = APIRouter(
    prefix="/users",
    tags = ['users']
)

@router.get("/me",response_model=UserResponseSchema)
def get_me(current_user:User = Depends(get_current_user)):
    return current_user