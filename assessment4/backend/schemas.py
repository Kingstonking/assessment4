from pydantic import BaseModel
from datetime import date

class Signup(BaseModel):
    email: str
    password: str

class Login(BaseModel):
    email: str
    password: str

class TaskCreate(BaseModel):
    title: str
    description: str
    due_date: date
    priority: str

class TaskUpdate(TaskCreate):
    status: str
