from fastapi import FastAPI  
from routers.file_router import router
from database.database import Base, engine
import database.models
app= FastAPI()
app.include_router(router)
Base.metadata.create_all(bind=engine)
