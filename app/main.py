from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
import app.schemas as schemas
import app.crud as crud

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Tasks API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}


@app.get("/tasks", response_model=list[schemas.TaskRead], tags=["tasks"])
def get_tasks(db: Session = Depends(get_db)):
    return crud.list_tasks(db)


@app.post("/tasks", response_model=schemas.TaskRead, status_code=201, tags=["tasks"])
def add_task(task_in: schemas.TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db, task_in)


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


@app.delete("/tasks", tags=["tasks"])
def clear_tasks(db: Session = Depends(get_db)):
    deleted = crud.clear_tasks(db)
    return {"deleted": deleted}
