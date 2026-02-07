from fastapi import FastAPI
from app.routes import users
from app.routes import employee
from app.routes import metrics
from app.core.database import Base, engine

app = FastAPI(title="User Service")

Base.metadata.create_all(bind=engine)

app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(employee.router, prefix="/employees", tags=["Employees"])
app.include_router(metrics.router, prefix="/employees/metrics", tags=["Metrics"])

@app.get("/health")
async def health():
    return {"status": "ok"}
