from fastapi import APIRouter,Depends,HTTPException
from app.schemas.user import UserRegisterSchema,UserResponseSchema,UserLoginSchema
from sqlalchemy.orm import Session
from app.database.sessions import get_db
from app.services.auth import register_user,login_user

router = APIRouter(
    prefix="/auth",
    tags = ["Authentication"]
)

@router.post("/register",response_model=UserResponseSchema,status_code=201)
def register(user_data:UserRegisterSchema,db:Session = Depends(get_db) ):

    user = register_user(db,user_data)

    if user is None:
        raise HTTPException(
            status_code=409,
            detail="Email already Registered"
        )

    return user

@router.post("/login")
def login(user_data:UserLoginSchema,db:Session = Depends(get_db)):

    access_token = login_user(db,user_data)

    if access_token is None:
        raise HTTPException(
            status_code=401,
            detail= "invalid Email or Password"
        )

    return {
        "access_token" : access_token,
        "token_type":"bearer"
    }



