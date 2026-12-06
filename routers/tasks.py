from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from database import get_session
from models import Task, TaskCreate, TaskUpdate
from services import task_service

router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("", response_model=Task, status_code=201)
def create_task(task: TaskCreate, session: Session = Depends(get_session)):
    return task_service.create_task(session, task)


# is_completed query parametridir: /tasks?is_completed=true
@router.get("", response_model=list[Task])
def get_tasks(is_completed: bool | None = None, session: Session = Depends(get_session)):
    return task_service.get_tasks(session, is_completed)


@router.get("/{task_id}", response_model=Task)
def get_task(task_id: int, session: Session = Depends(get_session)):
    task = task_service.get_task(session, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.patch("/{task_id}", response_model=Task)
def update_task(task_id: int, task: TaskUpdate, session: Session = Depends(get_session)):
    db_task = task_service.get_task(session, task_id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task_service.update_task(session, db_task, task)


@router.delete("/{task_id}")
def delete_task(task_id: int, session: Session = Depends(get_session)):
    task = task_service.get_task(session, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    task_service.delete_task(session, task)
    return {"message": "Task deleted"}
