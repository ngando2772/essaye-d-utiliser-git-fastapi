from fastapi import FastAPI
from pydantic import BaseModel
from datetime import date
import json


todo = FastAPI()

class TodoList(BaseModel):
    nom : str
    data: date
    description : str


store_todo : list

@todo.get("/")
async def home():
    return {"hello ":"world"}

@todo.get("/todo/")
async def read_todo():
    resultat = json(store_todo)
    return resultat


@todo.post("/todo")
async def crete_todo(todolist: TodoList):
    store_todo.append(todolist)
    return store_todo