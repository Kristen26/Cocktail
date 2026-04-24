from fastapi import FastAPI
import httpx
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api_url = "https://www.thecocktaildb.com/api/json/v1/1/filter.php?c=Cocktail"

@app.get("/")
async def get_cocktails():
    async with httpx.AsyncClient() as client:
        response = await client.get(api_url)
        data = response.json()
        return data.get("drinks", [])
