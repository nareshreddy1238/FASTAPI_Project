from fastapi import APIRouter, Depends, status, HTTPException
from ..import schemas, database, models
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from ..database import get_db

router = APIRouter(
    tags=['Users'],
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@router.post("/users")
def create_user(request: schemas.User, db: Session = Depends(get_db)):
    hashed_pw = pwd_context.hash(request.password)
    new_user = models.User(username=request.username, password=hashed_pw)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user