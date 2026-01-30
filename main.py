from fastapi import FastAPI
from src.routers.api import router as api_router

app = FastAPI(title="rbcapp1-monitor")

app.include_router(api_router)
