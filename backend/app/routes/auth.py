from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from ..database import get_db
from ..services.user import UserService
from ..schemas.user import UserCreate, UserOut, UserLogin
from ..auth.jwt import create_access_token

router = APIRouter(
    prefix='/auth',
    tags=['auth']
)

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


@router.post('/register', response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    service = UserService(db)
    return service.create_user(user_data)


@router.post('/login')
def login(user_data: UserLogin, db: Session = Depends(get_db)):
    service = UserService(db)
    user = service.get_user_model_by_email(user_data.email)  # берём модель
    if not pwd_context.verify(user_data.password, user.hashed_password): #type: ignore
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Неверный пароль'
        )
    token = create_access_token({'sub': str(user.id)})
    return {'access_token': token}


@router.get('/', response_model=list[UserOut])
def get_all_users(db: Session = Depends(get_db)):
    service = UserService(db)
    return service.get_all_users()


@router.get('/{user_id}', response_model=UserOut)
def get_user(user_id: int, db: Session = Depends(get_db)):
    service = UserService(db)
    return service.get_user_by_id(user_id)