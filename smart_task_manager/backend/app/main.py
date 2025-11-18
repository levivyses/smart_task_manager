from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app import models, crud, schemas, ai_task_generator
from app.dependencies import get_db

app = FastAPI(title="Smart Task Manager API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.post("/tasks/", response_model=schemas.Task)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db, task)

@app.get("/tasks/", response_model=list[schemas.Task])
def read_tasks(db: Session = Depends(get_db)):
    return crud.get_tasks(db)

@app.post("/tasks/generate/", response_model=list[schemas.Task])
def generate_ai_tasks(project_name: str, db: Session = Depends(get_db)):
    tasks = ai_task_generator.generate_tasks(project_name, n=5)
    for task in tasks:
        crud.create_task(db, task)
    return tasks
