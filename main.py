from fastapi import FastAPI

from app.database import Base
from app.database import engine

from app.routers.product import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Product Management API"
)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Product Management API"
    }