from fastapi import FastAPI, Request
from aiogram.types import Update
from relayflow.main import bot, dp

app = FastAPI()

@app.get("/")
async def home():
    return {"ok": True}

@app.post("/relayflow")
async def relayflow(request: Request):
    data = await request.json()
    update = Update(**data)

    await dp.feed_update(bot=bot, update=update)
