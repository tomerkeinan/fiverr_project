from fastapi import FastAPI
from database import engine, Base
from routes import links

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(links.router)
