from sqlmodel import Session, select

from models import Task, TaskCreate, TaskUpdate


def create_task(session: Session, task: TaskCreate) -> Task:
    db_task = Task.model_validate(task)
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task


def get_tasks(session: Session, is_completed: bool | None) -> list[Task]:
    statement = select(Task)
    if is_completed is not None:
        statement = statement.where(Task.is_completed == is_completed)
    return session.exec(statement).all()


def get_task(session: Session, task_id: int) -> Task | None:
    return session.get(Task, task_id)


def update_task(session: Session, db_task: Task, task: TaskUpdate) -> Task:
    task_data = task.model_dump(exclude_unset=True)
    db_task.sqlmodel_update(task_data)

    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task


def delete_task(session: Session, task: Task) -> None:
    session.delete(task)
    session.commit()
