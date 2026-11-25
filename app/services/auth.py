from sqlalchemy.orm import Session
from app.schemas.user import UserRegisterSchema,UserLoginSchema,ForgotPasswordSchema
from app.models.user import User
from app.utils.jwt import create_access_token
from app.utils.security import hash_password, verify_password
from app.utils.verification import create_verification_link,create_password_reset_link,validate_password_reset_token
from app.services.email import send_email
from datetime import datetime , timezone



def register_user(db:Session,user_data:UserRegisterSchema):

    existing_user = db.query(User).filter(User.email == user_data.email).first()

    if existing_user:
        return None

    hashed_password = hash_password(user_data.password)

    new_user = User(
        name = user_data.name,
        email = user_data.email,
        hashed_password = hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    verification_link = create_verification_link(new_user.id)
    subject = "Verify Your Email - Billing API"
    body = f"""
    Hello {new_user.name},

    Thank you for registering with Billing API.

    Please click the link below to verify your email:

    {verification_link}

    This link expires in 15 minutes.

    Thank you,
    Billing API Team
    """

    send_email(
        to_email=new_user.email,
        subject=subject,
        body = body
    )

    return new_user

def login_user(db:Session,user_data:UserLoginSchema):

    existing_user = db.query(User).filter(User.email == user_data.email).first()

    if not existing_user:
        return None

    password_verification = verify_password(user_data.password,existing_user.hashed_password)

    if not password_verification:
        return None

    access_token = create_access_token(existing_user.id)

    return access_token

def forgot_password(db:Session,email:str):

    existing_user = db.query(User).filter(User.email == email).first()

    if not existing_user:
        return {"message":"if the account exists, a password reset link will be sent."}

    reset_password_link = create_password_reset_link(existing_user.id)
    subject = "Reset your password - Billing -API"
    body = f"""
        Hello {existing_user.name},

        Please click the link below to reset your password:

        {reset_password_link}

        This link expires in 15 minutes.

        Thank you,
        Billing API Team
        """

    send_email(
        to_email = existing_user.email,
        subject = subject,
        body = body
    )
    return {
        "message": "If the account exists, a password reset link will be sent."
    }

def reset_password(db:Session,token:str,new_password:str):

    user_id = validate_password_reset_token(db,token)

    if user_id is None:
        return None

    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        return None

    hashed_password = hash_password(new_password)
    user.hashed_password = hashed_password
    user.password_reset_at = datetime.now(timezone.utc)

    db.commit()
    db.refresh(user)

    return {"message": "Password reset successful"}

