from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..services.user import UserService
from ..schemas.user import UserCreate, UserOut

router = APIRouter(
    prefix='/auth',
    tags=['auth']
)

@router.get('/', response_model=List[UserOut], status_code=status.HTTP_200_OK)
def get_all_users(db: Session = Depends(get_db)):
    service = UserService(db)
    return service.get_all_users()

@router.post('/register', response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    service = UserService(db)
    return service.create_user(user_data)

@router.get('/{user_id}', response_model=UserOut, status_code=status.HTTP_200_OK)
def get_user(user_id: int, db: Session = Depends(get_db)):
    service = UserService(db)
    return service.get_user_by_id(user_id)