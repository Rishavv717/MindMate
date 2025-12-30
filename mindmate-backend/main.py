from fastapi import FastAPI
from app.database import Base, engine
from app.routers import chat, mood

Base.metadata.create_all(bind=engine)

app = FastAPI(title="MindMate API")

app.include_router(chat.router, prefix="/chat")
app.include_router(mood.router, prefix="/mood")