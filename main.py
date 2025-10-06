from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="OPI-House-Price", version="0.1.0")

class Input(BaseModel):
    area: float
    rooms: int

@app.post("/predict")
def predict_price(payload: Input):
    price = payload.area * 2_500_000 + payload.rooms * 20_000_000
    return {"price": price, "currency": "COP"}