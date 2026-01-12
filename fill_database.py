import sqlite3
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "task.db"

def create_and_fill():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title VARCHAR(200),
        description TEXT,
        status VARCHAR(20),
        user_id INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')

    cursor.execute("DELETE FROM tasks")

    tasks = [
        ('Изучить FastAPI', 'Пройти документацию', 'done', 1),
        ('Настроить БД', 'PostgreSQL + SQLAlchemy', 'in_progress', 1),
        ('Написать тесты', 'Pytest для API', 'todo', 2),
        ('Деплой', 'Docker + CI/CD', 'todo', 2)
    ]

    cursor.executemany(
        "INSERT INTO tasks (title, description, status, user_id) VALUES (?, ?, ?, ?)",
        tasks
    )

    conn.commit()

    cursor.execute("SELECT COUNT(*) FROM tasks")
    count = cursor.fetchone()[0]
    print(f"В таблицу добавлено {count} записей")
    
    cursor.execute("SELECT id, title, status, user_id, created_at FROM tasks ORDER BY id")
    for row in cursor.fetchall():
        print(f"ID: {row[0]:2} | Title: {row[1]:30} | Status: {row[2]:12} | User: {row[3]} | Created: {row[4]}")
    
    conn.close()
    print("Файл базы данных: task.db")

if __name__ == "__main__":
    create_and_fill()