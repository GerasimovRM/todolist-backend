from sqlalchemy.orm import Session
import app.models as models
import app.schemas as schemas


def list_tasks(db: Session):
    return db.query(models.Task).order_by(models.Task.id.asc()).all()


def create_task(db: Session, task_in: schemas.TaskCreate):
    task = models.Task(text=task_in.text, completed=False)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task_id: int) -> bool:
    task = db.get(models.Task, task_id)
    if not task:
        return False
    db.delete(task)
    db.commit()
    return True


def toggle_task(db: Session, task_id: int):
    task = db.get(models.Task, task_id)
    if not task:
        return None
    task.completed = not task.completed
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def clear_tasks(db: Session) -> int:
    count = db.query(models.Task).delete()
    db.commit()
    return count
