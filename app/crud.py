from sqlalchemy.orm import Session
import app.models as models
import app.schemas as schemas

# Spaces
def list_spaces(db: Session):
    return db.query(models.Space).order_by(models.Space.id.asc()).all()

def create_space(db: Session, space_in: schemas.SpaceCreate):
    space = models.Space(name=space_in.name)
    db.add(space)
    db.commit()
    db.refresh(space)
    return space

def delete_space(db: Session, space_id: int) -> bool:
    space = db.get(models.Space, space_id)
    if not space:
        return False
    db.delete(space)
    db.commit()
    return True

# Tasks
def list_tasks(db: Session, space_id: int):
    return db.query(models.Task).filter(models.Task.space_id == space_id).order_by(models.Task.id.asc()).all()

def create_task(db: Session, task_in: schemas.TaskCreate, space_id: int):
    task = models.Task(text=task_in.text, completed=False, space_id=space_id)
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

def clear_tasks(db: Session, space_id: int) -> int:
    count = db.query(models.Task).filter(models.Task.space_id == space_id).delete()
    db.commit()
    return count
