from fastapi import FastAPI
from fastapi.responses import JSONResponse 

app = FastAPI()

@app.get("/ping")
def ping():
    return JSONResponse(content={"message": "pong"})

@app.get("/sum")
def sum_numbers(a: int, b: int):
    result = a+b
    return JSONResponse(content={"result":result})

