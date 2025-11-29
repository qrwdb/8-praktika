from fastapi import FastAPI
from routes.users import user_router
from routes.events import event_router
from database.connection import init_db
import uvicorn

app = FastAPI()


@app.on_event("startup")
async def startup_event():
    await init_db()

app.include_router(user_router, prefix="/user")
app.include_router(event_router, prefix="/event")

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8080)