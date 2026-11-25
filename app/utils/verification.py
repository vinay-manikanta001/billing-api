from datetime import datetime,timezone,timedelta
import jwt
from sqlalchemy.orm import Session
from app.core.config import settings
from app.models.user import User

def create_verification_token(user_id:int) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=15)

    payload = {
        "sub":str(user_id),
        "exp":expire,
        "type":"email_verification"
    }

    token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM

    )

    return token

def token_validation(token:str) -> int | None:

    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM]
        )


        token_type = payload.get("type")

        if token_type != "email_verification":
            return None

        user_id = payload.get("sub")
        if user_id is None:
            return None

        try:
            user_id = int(user_id)

        except (ValueError,TypeError):
            return None

        return user_id


    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None


def create_verification_link(user_id:int) -> str:
    token = create_verification_token(user_id)

    verification_url = (
        f"{settings.BASE_URL}"
        f"/api/v1/auth/verify-email?token={token}"
    )

    return verification_url


def create_password_reset_token(user_id:int) ->str:

    expire = datetime.now(timezone.utc) + timedelta(minutes=15)

    payload = {
        "sub" : str(user_id),
        "exp": expire,
        "type" : "password_reset",
        "iat": datetime.now(timezone.utc)
    }

    reset_token = jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )

    return reset_token

def validate_password_reset_token(db:Session ,token:str) -> int | None:

    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM]
        )

        token_type = payload.get("type")
        issued_at = payload.get("iat")

        if token_type != "password_reset":
            return None

        if issued_at is None:
            return None

        user_id = payload.get("sub")

        if user_id is None:
            return None

        try:
            user_id = int(user_id)

        except(ValueError,TypeError):
            return None

        user = db.query(User).filter(User.id == user_id).first()

        if user is None:
            return None

        #check whether token is already user

        if user.password_reset_at is not None:
            password_reset_timestamp = user.password_reset_at.timestamp()

            if issued_at <= password_reset_timestamp:
                return None

        return user_id
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None


def create_password_reset_link(user_id:int) ->str:

    token = create_password_reset_token(user_id)

    password_reset_link = (
        f"{settings.BASE_URL}"
        f"/api/v1/auth/reset-password?token={token}"
    )

    return password_reset_link

























