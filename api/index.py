from fastapi import FastAPI
from backend.universities import search
app = FastAPI()
@app.get("/api/index")
def catalog(city: str = ""):
    return {"universities": search(city), "notice": "Discovery leads only; program data not verified."}
