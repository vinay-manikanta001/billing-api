from fastapi import APIRouter,Depends
from app.database.sessions import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
router = APIRouter(
    prefix="/health",
    tags=["Health"]
)

@router.get("/")
def health_check(db:Session = Depends(get_db)):
    db.execute(text("SELECT "))

    return {"status": "healthy","message":"Database connection is successful"}