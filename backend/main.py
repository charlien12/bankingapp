from fastapi import FastAPI
from routers import UsersRouters
from core.config import settings
from core.db import engine, Base

app=FastAPI(
    title=settings.PROJECT_Title,
    description=settings.PROJECT_DESC
)#Base.metadata.create_all(bind=engine)
app.include_router(UsersRouters.router)
