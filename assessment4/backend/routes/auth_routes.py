from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models import User
from backend.schemas import Signup, Login
from backend.auth import create_token

router = APIRouter()

@router.post("/signup")
def signup(data: Signup, db: Session = Depends(get_db)):
    user = User(email=data.email, password=data.password)
    db.add(user)
    db.commit()
    return {"message": "User created"}

@router.post("/login")
def login(data: Login, db: Session = Depends(get_db)):
    user = db.query(User).filter(
        User.email == data.email,
        User.password == data.password
    ).first()

    token = create_token(user.id)
    return {"access_token": token}
