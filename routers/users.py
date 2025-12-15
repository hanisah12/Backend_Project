from fastapi import APIRouter, Depends
from models.users import Users
from schemas.users import UserTable
from sqlalchemy.orm import Session
from dependencies import get_db

users_router = APIRouter(prefix="/users", tags=["USERS"])

@users_router.get("/users/")
def read_users(db: Session = Depends(get_db)):
    users = db.query(Users).all()
    return users

@users_router.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(Users).filter(Users.id == user_id).first()
    if user:
        return user
    return {"error": "User not found"}

@users_router.post("/users/")
def create_user(user: UserTable, db: Session = Depends(get_db)):
    new_user = Users(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@users_router.put("/users/{user_id}")
def update_user(user_id: int, user: UserTable, db:Session = Depends(get_db)):
    existing_user = db.query(Users).filter(Users.id == user_id).first()
    if existing_user:
        existing_user.name = user.name
        existing_user.email = user.email   
        existing_user.phone = user.phone
        existing_user.password = user.password
        db.commit()
        return existing_user
    return {"error": "User not found"}

@users_router.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    existing_user = db.query(Users).filter(Users.id == user_id).first()
    if existing_user:
        db.delete(existing_user)
        db.commit()
        return {"message": "User deleted successfully"}
    return {"error": "User not found"}

