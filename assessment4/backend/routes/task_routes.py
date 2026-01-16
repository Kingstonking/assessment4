from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.models import Task
from backend.schemas import TaskCreate, TaskUpdate
from jose import jwt
from backend.auth import SECRET_KEY, ALGORITHM

router = APIRouter(prefix="/tasks")

def get_user_id(token: str):
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    return int(payload["sub"])

@router.post("/")
def create_task(task: TaskCreate, token: str, db: Session = Depends(get_db)):
    user_id = get_user_id(token)
    t = Task(**task.dict(), user_id=user_id)
    db.add(t)
    db.commit()
    return {"message": "Task created"}

@router.get("/")
def list_tasks(token: str, db: Session = Depends(get_db)):
    user_id = get_user_id(token)
    return db.query(Task).filter(Task.user_id == user_id).all()

@router.put("/{task_id}")
def update_task(task_id: int, task: TaskUpdate, db: Session = Depends(get_db)):
    t = db.query(Task).get(task_id)
    for k, v in task.dict().items():
        setattr(t, k, v)
    db.commit()
    return {"message": "Updated"}

@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    t = db.query(Task).get(task_id)
    db.delete(t)
    db.commit()
    return {"message": "Deleted"}
