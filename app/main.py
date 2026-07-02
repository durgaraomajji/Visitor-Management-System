from fastapi import FastAPI

from app.database import Base, engine

from app.routers import auth
from app.routers import visitors
from app.routers import visits

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Visitor Management System",
    version="1.0.0",
    description="Visitor Management System using FastAPI and MySQL"
)

app.include_router(auth.router)
app.include_router(visitors.router)
app.include_router(visits.router)


@app.get("/")
def root():
    return {
        "message": "Welcome to Visitor Management System API"
    }