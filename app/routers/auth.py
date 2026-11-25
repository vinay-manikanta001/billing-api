from fastapi import APIRouter,Depends,HTTPException
from app.schemas.user import UserRegisterSchema,UserResponseSchema,UserLoginSchema,ForgotPasswordSchema,ResetPasswordSchema
from sqlalchemy.orm import Session
from app.database.sessions import get_db
from app.services.auth import register_user,login_user,forgot_password as forgot_password_service,reset_password as reset_password_service
from app.models import User
from app.utils.verification import token_validation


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

@router.get("/verify-email")
def verify_email(token:str,db:Session = Depends(get_db)):

    user_id = token_validation(token)

    if user_id is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or Expired Verification Token"
        )

    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    if user.is_verified:
        return {"message":"Email already verified"}

    user.is_verified = True

    db.commit()

    return {"message": "Email verified successfully"}

@router.post("/forgot-password")
def forgot_password(email:ForgotPasswordSchema,db:Session = Depends(get_db)):
    result = forgot_password_service(db,email.email)

    return result

@router.post("/reset-password")
def reset_password(reset:ResetPasswordSchema,db:Session = Depends(get_db)):

    result = reset_password_service(db,reset.token,reset.new_password)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail = "invalid or expired reset token"
        )

    return result












