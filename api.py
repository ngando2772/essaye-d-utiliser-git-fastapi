from fastapi import FastAPI
import uvicorn
from typing import Optional # rendre les parametres optional
from pydantic import BaseModel # sert à la gestion de base de donnée et validation



app = FastAPI()

class Userout(BaseModel):
    id: int
    nom: str
    age: int
    taille: float

class Userint(BaseModel):
    id: int
    nom: str
    age: int
    taille: float

@app.get("/")
async def hello_world():
    return {"hello":"world"}

@app.post("/users/",response_model=Userint, response_model_exclude={"taille"})
async def write_user(user: Userint):
    return user

if __name__=="__name__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
