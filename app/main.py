from fastapi import FastAPI
from app.routers import auth, users, records, dashboard, health

app = FastAPI(title="Finance Dashboard API")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(records.router)
app.include_router(dashboard.router)
app.include_router(health.router)

@app.get("/")
async def root():
    return {"message": "Welcome to Finance Dashboard API"}
