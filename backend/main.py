from fastapi import FastAPI
from routers import UsersRouters
app=FastAPI(
    title="NextGen FastAPI - Bank Application",
    description="Fully Feature banking API built with FastAPI"
)
app.include_router(UsersRouters.router)
