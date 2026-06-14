from fastapi import FastAPI
from app.database import Base, engine
from app.routers import auth

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="EKIVA API",
    description="African Digital Marketplace",
    version="1.0.0"
)

app.include_router(auth.router)


@app.get("/")
def root():
    return {"message": "Welcome to EKIVA API"} 