from fastapi import FastAPI
from app.routes import users
from app.routes import employee

app = FastAPI(title="User Service")

app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(employee.router, prefix="/employee", tags=["Employee"])



@app.get("/health")
async def health():
    return {"status": "ok"}
