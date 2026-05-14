from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from ..database import Base

class Task(Base):
    __tablename__ = 'task'
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    done = Column(Boolean, default=False)
    user_id = Column(Integer, ForeignKey("users.id"))