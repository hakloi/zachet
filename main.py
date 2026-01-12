from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional

from database import get_async_session
from database_model import Task
from validation_models import TaskOut, TaskCreate, TaskUpdate, TaskStatus

app = FastAPI(title="Task Management API")

@app.get("/tasks", response_model=list[TaskOut])
async def get_tasks(
    status: Optional[TaskStatus] = Query(None, description="Фильтр по статусу"),
    user_id: Optional[int] = Query(None, gt=0, description="Фильтр по id"),
    session: AsyncSession = Depends(get_async_session)
):
    query = select(Task)
    
    if status:
        query = query.where(Task.status == status.value)
    if user_id:
        query = query.where(Task.user_id == user_id)
    
    result = await session.execute(query)
    tasks = result.scalars().all()
    return tasks

@app.post("/tasks", response_model=TaskOut, status_code=201)
async def create_task(
    task_data: TaskCreate,
    session: AsyncSession = Depends(get_async_session)
):
    db_task = Task(**task_data.model_dump())
    session.add(db_task)
    await session.commit()
    await session.refresh(db_task)
    return db_task

@app.put("/tasks/{task_id}", response_model=TaskOut)
async def update_task(
    task_id: int,
    task_update: TaskUpdate,
    session: AsyncSession = Depends(get_async_session)
):
    result = await session.execute(
        select(Task).where(Task.id == task_id)
    )
    db_task = result.scalar_one_or_none()
    
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    update_data = task_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_task, field, value)
    
    await session.commit()
    await session.refresh(db_task)
    return db_task

@app.delete("/tasks/{task_id}", status_code=204)
async def delete_task(
    task_id: int,
    session: AsyncSession = Depends(get_async_session)
):
    result = await session.execute(
        select(Task).where(Task.id == task_id)
    )
    db_task = result.scalar_one_or_none()
    
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    await session.delete(db_task)
    await session.commit()
    return None