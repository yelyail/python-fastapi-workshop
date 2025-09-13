from fastapi import FastAPI
from app.core.db import Base, engine

# from app.features.items.models import Item
from app.features.Songs.router import router as songs_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Vertical Slice (Repo + Service)")
@app.get("/")
def hello_world():
    return {"msg": "Hello, World!"}

app.include_router(songs_router)

def hello_world():
    return "Hello, World!"

app.include_router(songs_router)