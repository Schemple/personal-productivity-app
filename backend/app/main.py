from pydantic import BaseModel
from fastapi import FastAPI
from app.api import register_routes
from app.logging_config import configure_logging, LogLevels

configure_logging(LogLevels.debug)
app = FastAPI()
register_routes(app)

@app.get("/")
async def root():
    return {"message": "Initiating!"}
