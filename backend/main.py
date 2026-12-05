from pydantic import BaseModel
from fastapi import FastAPI
from api import include_router
from logging_config import configure_logging, LogLevels

configure_logging(LogLevels.debug)
app = FastAPI()
include_router(app)

@app.get("/")
async def root():
    return {"message": "Initiating!"}
