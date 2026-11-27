from app.models.user import User
from app.utils.jwt import oauth2_scheme,decode_access_token
from fastapi import Depends,HTTPException
from sqlalchemy.orm import Session
from app.database.sessions import get_db

def get_token(
    credentials = Depends(oauth2_scheme)
):
    return credentials.credentials

def get_current_user(token:str = Depends(get_token),db:Session = Depends(get_db)):

    payload = decode_access_token(token)

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or Expired Token"
        )

    user_id = payload.get("sub")

    if user_id is None:
        raise HTTPException(
            status_code=401,
            detail = "Invalid Token"
        )

    try:
        user_id = int(user_id)
    except (ValueError, TypeError):
        raise HTTPException(status_code=401, detail="Invalid Token")

    db_user = db.query(User).filter(User.id == user_id).first()

    if db_user is None:
        raise HTTPException(
            status_code=401,
            detail = "User not found"
        )

    return db_user

def get_current_admin(current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )

    return current_user