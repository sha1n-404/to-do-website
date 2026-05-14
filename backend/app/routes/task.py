from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..services.task import TaskService
from ..schemas.task import TaskCreate, TaskOut
from ..auth.jwt import get_current_user
from ..models.user import User

router = APIRouter(
    prefix='/tasks',
    tags=['tasks']
)


@router.get('/', response_model=List[TaskOut])
def get_all_tasks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = TaskService(db)
    user_id: int = current_user.id  # type: ignore
    return service.get_all_tasks(user_id)

@router.post('/', response_model=TaskOut, status_code=status.HTTP_201_CREATED)
def create_task(
    task_data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = TaskService(db)
    user_id: int = current_user.id  # type: ignore
    return service.create_task(task_data, user_id)

@router.put('/{task_id}', response_model=TaskOut)
def update_task(
    task_id: int,
    task_data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = TaskService(db)
    user_id: int = current_user.id  # type: ignore
    return service.update_task(task_id, task_data, user_id)

@router.delete('/{task_id}')
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    service = TaskService(db)
    user_id: int = current_user.id  # type: ignore
    return service.delete_task(task_id, user_id)