from fastapi import FastAPI
from model_schemas import ShortUrl, User


app = FastAPI()



@app.get("/get_url")
async def get_url_data(url_id):
    pass

@app.post("/create_url")
async def create_url(url: ShortUrl):
    pass
