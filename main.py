from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class AddRequest(BaseModel):
    a: float
    b: float


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/add")
def add_numbers(payload: AddRequest):
    a = payload.a
    b = payload.b
    
    result = a + b

    return {"result": result}
