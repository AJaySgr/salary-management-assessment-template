from fastapi import FastAPI
from app.routes import users

app = FastAPI(title="User Service")

app.include_router(users.router, prefix="/users", tags=["Users"])



@app.get("/health")
async def health():
    return {"status": "ok"}
