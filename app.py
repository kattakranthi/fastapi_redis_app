from fastapi import FastAPI
from routes import router

app = FastAPI(title="Production-Ready Redis API")

app.include_router(router, prefix="/api")
