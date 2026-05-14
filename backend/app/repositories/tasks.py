from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.task import Task
from ..schemas.task import TaskCreate

class TaskRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, user_id: int) -> List[Task]:
        return self.db.query(Task).filter(Task.user_id == user_id).all()

    def get_by_id(self, task_id: int) -> Optional[Task]:
        return self.db.query(Task).filter(Task.id == task_id).first()

    def create(self, task_data: TaskCreate, user_id: int) -> Task:
        db_task = Task(**task_data.model_dump(), user_id=user_id)
        self.db.add(db_task)
        self.db.commit()
        self.db.refresh(db_task)
        return db_task

    def update(self, task_id: int, task_data: TaskCreate) -> Optional[Task]:
        db_task = self.get_by_id(task_id)
        if not db_task:
            return None
        for key, value in task_data.model_dump().items():
            setattr(db_task, key, value)
        self.db.commit()
        self.db.refresh(db_task)
        return db_task

    def delete(self, task_id: int) -> bool:
        db_task = self.get_by_id(task_id)
        if not db_task:
            return False
        self.db.delete(db_task)
        self.db.commit()
        return True