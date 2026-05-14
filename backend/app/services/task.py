from sqlalchemy.orm import Session
from typing import List
from ..repositories.tasks import TaskRepository
from ..schemas.task import TaskCreate, TaskOut
from fastapi import HTTPException, status
from ..cache.redis import get_tasks_cache, set_tasks_cache, invalidate_tasks_cache


class TaskService:
    def __init__(self, db: Session):
        self.repository = TaskRepository(db)

    def get_task_by_id(self, task_id: int) -> TaskOut:
        task = self.repository.get_by_id(task_id)
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f'Task with id {task_id} not found'
            )
        return TaskOut.model_validate(task)

    def get_all_tasks(self, user_id: int) -> List[TaskOut]:
        cached = get_tasks_cache(user_id)
        if cached:
            return cached
        tasks = self.repository.get_all(user_id)
        result = [TaskOut.model_validate(task) for task in tasks]
        set_tasks_cache(user_id, [t.model_dump() for t in result])
        return result

    def create_task(self, task_data: TaskCreate, user_id: int) -> TaskOut:
        task = self.repository.create(task_data, user_id)
        invalidate_tasks_cache(user_id)
        return TaskOut.model_validate(task)

    def update_task(self, task_id: int, task_data: TaskCreate, user_id: int) -> TaskOut:
        task = self.repository.update(task_id, task_data)
        if not task:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Task {task_id} not found')
        invalidate_tasks_cache(user_id)
        return TaskOut.model_validate(task)

    def delete_task(self, task_id: int, user_id: int) -> dict:
        result = self.repository.delete(task_id)
        if not result:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Task {task_id} not found')
        invalidate_tasks_cache(user_id)
        return {'message': f'Task {task_id} deleted'}
    
