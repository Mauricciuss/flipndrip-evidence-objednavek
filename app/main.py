from fastapi import FastAPI
from fastapi.responses import PlainTextResponse

from app.config import get_settings


settings = get_settings()

app = FastAPI(title=settings.app_name)


@app.get("/", response_class=PlainTextResponse)
async def home():
    return "FlipnDrip application is running"
