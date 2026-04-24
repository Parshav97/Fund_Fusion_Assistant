from fastapi import FastAPI
import logging


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(pathname)s:%(lineno)d - %(message)s'
)

logger = logging.getLogger("app")

# IN MEMORY SAVER IT IS IMPORTANT TO CONFIGURE
# config={"configurable": {"thread_id": "user_123"}}


app = FastAPI()

@app.get("/")
def index():
    return {"status":"success"}

