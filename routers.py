#4to controladores
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from services import UserService
from schemas import UserCreate, UserResponse
from repositories import UserRepository

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    return UserService.get_all_users(db)


@router.post("/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    try:
        return UserService.create_user(
            db,
            user.username,
            user.name,
            user.password
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    if not UserService.delete_user(db, user_id):
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return {"message": "Usuario eliminado"}


@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserCreate, db: Session = Depends(get_db)):
    try:
        updated = UserService.update_user(
            db,
            user_id,
            user.username,
            user.name,
            user.password
        )
        if not updated:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        return updated
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/crear_user_sp")
def create_user_sp(email: str, name: str, password: str, db: Session = Depends(get_db)):
    result = UserRepository.call_sp_create_user(db, email, name, password)
    return result