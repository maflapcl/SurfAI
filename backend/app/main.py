from fastapi import FastAPI
from app.routes.health import router

app = FastAPI(
    title="SurfAI API",
    description="API responsável pelo backend do SurfAI",
    version="0.1.0"
)

app.include_router(router)