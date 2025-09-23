from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine, get_db
import app.crud as crud
import app.schemas as schemas

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Tasks API", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Spaces
@app.get("/spaces", response_model=list[schemas.SpaceRead], tags=["spaces"])
def get_spaces(db: Session = Depends(get_db)):
    return crud.list_spaces(db)


@app.post("/spaces", response_model=schemas.SpaceRead, status_code=201, tags=["spaces"])
def add_space(space_in: schemas.SpaceCreate, db: Session = Depends(get_db)):
    return crud.create_space(db, space_in)


@app.delete("/spaces/{space_id}", status_code=204, tags=["spaces"])
def remove_space(space_id: int, db: Session = Depends(get_db)):
    ok = crud.delete_space(db, space_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Space not found")
    return


# Tasks
@app.get("/spaces/{space_id}/tasks", response_model=list[schemas.TaskRead], tags=["tasks"])
def get_tasks(space_id: int, db: Session = Depends(get_db)):
    return crud.list_tasks(db, space_id)


@app.post("/spaces/{space_id}/tasks", response_model=schemas.TaskRead, status_code=201, tags=["tasks"])
def add_task(space_id: int, task_in: schemas.TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db, task_in, space_id)


@app.delete("/tasks/{task_id}", status_code=204, tags=["tasks"])
def delete_task(task_id: int, db: Session = Depends(get_db)):
    ok = crud.delete_task(db, task_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Task not found")
    return


@app.patch("/tasks/{task_id}/toggle", response_model=schemas.TaskRead, tags=["tasks"])
def toggle_task(task_id: int, db: Session = Depends(get_db)):
    task = crud.toggle_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.delete("/spaces/{space_id}/tasks", tags=["tasks"])
def clear_tasks(space_id: int, db: Session = Depends(get_db)):
    deleted = crud.clear_tasks(db, space_id)
    return {"deleted": deleted}
