from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
from ..models.user import User
from ..schemas.user import UserCreate
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UserRepository:
    def __init__(self, db: Session):
        self.db = db
        
    def get_all(self) -> List[User]:
        return self.db.query(User).all()
    
    def get_by_id(self, user_id: int) -> Optional[User]:
        return self.db.query(User).filter(User.id == user_id).first()
    
    def get_by_email(self, email: str) -> Optional[User]:
        return self.db.query(User).filter(User.email == email).first()
    
    def create(self, user_data: UserCreate):
        hashed = pwd_context.hash(user_data.password)
        db_user = User(
            email=user_data.email,
            hashed_password=hashed
        )
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user
    