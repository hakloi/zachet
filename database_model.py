from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Integer, Text, DateTime, func
from typing import Optional

# родительский класс для всех элементов модели бд
class Base(DeclarativeBase):
    pass

# связь объектов питона и релационных моделей
class Task(Base):
    __tablename__ = "tasks"

    # то есть наша айди это отображенный инт питона
    # который является колонкой первичный ключ
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(20), default="todo")
    user_id: Mapped[int] = mapped_column(Integer, nullable=False)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    
    
# CREATE TABLE tasks (
#     id SERIAL PRIMARY KEY,
#     title VARCHAR(200),
#     description TEXT,
#     status VARCHAR(20),
#     user_id INTEGER,
#     created_at TIMESTAMP DEFAULT NOW()
# );

# INSERT INTO tasks (title, description, status, user_id) VALUES
# ('Изучить FastAPI', 'Пройти документацию', 'done', 1),
# ('Настроить БД', 'PostgreSQL + SQLAlchemy', 'in_progress', 1),
# ('Написать тесты', 'Pytest для API', 'todo', 2),
# ('Деплой', 'Docker + CI/CD', 'todo', 2);




