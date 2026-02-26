
from fastapi import FastAPI

fastapi_app = FastAPI()

@fastapi_app.get("/prueba/")
async def prueba()-> str:
    return "hola mundo"



