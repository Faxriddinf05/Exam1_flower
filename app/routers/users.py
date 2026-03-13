from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from app.db.connection import get_db
from app.models.users import User
from app.schemas.users import UserCreate, UserUpdate, UserResponse

router = APIRouter(tags=["Users"], prefix="/user_router")

@router.get("/", response_model=list[UserResponse])
def get_users(db = Depends(get_db)):
    return db.execute(select(User)).scalars().all()

@router.post("/")
def add_user(data: UserCreate, db = Depends(get_db)):
    new_user = User(
        full_name = data.full_name,
        phone = data.phone
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.put("/")
def update_user(user_id: int, data: UserUpdate, db=Depends(get_db)):
    user = db.execute(select(User).where(User.id == user_id)).scalars().first()

    user.full_name = data.full_name
    user.phone = data.phone
    db.commit()
    db.refresh(user)
    return user

@router.delete("/")
def delete_user(user_id: int, db = Depends(get_db)):
    user = db.execute(select(User).where(User.id == user_id)).scalars().first()
    if not user:
        raise HTTPException(404, "User not found")
    db.delete(user)
    db.commit()
    return {"message": "User deleted successfully"}