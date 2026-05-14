from sqlalchemy.orm import Session
from typing import List
from ..repositories.users import UserRepository
from ..schemas.user import UserCreate, UserOut
from fastapi import HTTPException, status
from ..models.user import User

class UserService:
    def __init__(self, db: Session):
        self.repository = UserRepository(db)
        
    def get_all_users(self) -> List[UserOut]:
        users = self.repository.get_all()
        return [UserOut.model_validate(user) for user in users]
    
    def get_user_by_id(self, user_id: int) -> UserOut:
        users = self.repository.get_by_id(user_id)
        if not users:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f'Category with id {user_id} not found'
            )
        return UserOut.model_validate(users)
    
    def get_user_by_email(self, email: str) -> UserOut:
        email = self.repository.get_by_email(email)
        if not email:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f'Category with email {email} not found'
            )
        return UserOut.model_validate(email)
    
    def create_user(self, user_data) -> UserOut:
        users = self.repository.create(user_data)
        return UserOut.model_validate(users)
    
    def get_user_model_by_email(self, email: str) -> User:
        user = self.repository.get_by_email(email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f'User with email {email} not found'
            )
        return user