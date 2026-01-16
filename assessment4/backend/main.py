from fastapi import FastAPI
from backend.database import Base, engine
from backend.routes.auth_routes import router as auth_router
from backend.routes.task_routes import router as task_router


Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(auth_router)
app.include_router(task_router)
