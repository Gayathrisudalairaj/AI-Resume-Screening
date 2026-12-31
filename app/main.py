from fastapi import FastAPI
from app.routers.auth_router import router as auth_router
from app.database.seed import create_default_admin

app = FastAPI()

@app.on_event("startup")
async def startup_event():
    await create_default_admin()

app.include_router(auth_router)
