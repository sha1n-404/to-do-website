FRONTEND WRITE WITH AI

# Todo List App

Учебный проект — менеджер задач с авторизацией через JWT и кэшированием через Redis.

## Стек

- **Backend:** Python, FastAPI, SQLAlchemy, SQLite
- **Auth:** JWT (python-jose), bcrypt (passlib)
- **Cache:** Redis
- **Deploy:** Docker, Docker Compose
- **Frontend:** HTML + JS (vanilla)

## Структура проекта

todo_list/
├── backend/
│   ├── app/
│   │   ├── auth/          # JWT логика
│   │   ├── cache/         # Redis кэш
│   │   ├── models/        # SQLAlchemy модели
│   │   ├── repositories/  # Работа с БД
│   │   ├── routes/        # API роуты
│   │   ├── schemas/       # Pydantic схемы
│   │   ├── services/      # Бизнес логика
│   │   ├── database.py
│   │   └── main.py
│   ├── Dockerfile
│   ├── run.py
│   └── pyproject.toml
├── frontend/
│   └── todo_app_frontend.html
├── docker-compose.yml
└── README.md

## Запуск через Docker

1. Установи Docker Desktop
2. Клонируй репозиторий

git clone https://github.com/твой_username/todo_list.git
cd todo_list

3. Запусти

docker-compose up --build

4. Открой backend: http://localhost:8000/docs
5. Открой frontend: файл frontend/todo_app_frontend.html в браузере

## Запуск без Docker

cd backend
uv sync
uv run python run.py

## API

| Метод | Роут | Описание |
|-------|------|----------|
| POST | /auth/register | Регистрация |
| POST | /auth/login | Вход, возвращает JWT |
| GET | /tasks/ | Список задач (JWT) |
| POST | /tasks/ | Создать задачу (JWT) |
| PUT | /tasks/{id} | Обновить задачу (JWT) |
| DELETE | /tasks/{id} | Удалить задачу (JWT) |
