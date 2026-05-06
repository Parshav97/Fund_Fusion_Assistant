from fastapi import FastAPI
from routers.file_router import files
from routers.bot_router import bot
import logging


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(pathname)s:%(lineno)d - %(message)s'
)

logger = logging.getLogger("app")

app = FastAPI()

app.include_router(files, prefix="/files")
app.include_router(bot, prefix="/bot")

@app.get("/")
def index():
    return {"status":"success"}

