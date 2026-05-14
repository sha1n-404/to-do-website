from .task import router as task_router
from .auth import router as auth_router
from .users import router as user_router

__all__ = ['user_router', 'task_router', 'auth_router']