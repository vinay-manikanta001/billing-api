from datetime import datetime,timezone,timedelta
import jwt

from app.core.config import settings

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

