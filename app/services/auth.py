from sqlalchemy.orm import Session
from app.schemas.user import UserRegisterSchema,UserLoginSchema
from app.models.user import User
from app.utils.jwt import create_access_token
from app.utils.security import hash_password, verify_password
from app.utils.verification import create_verification_link
from app.services.email import send_email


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
