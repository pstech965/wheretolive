from fastapi import FastAPI
from sqlmodel import SQLModel

app= FastAPI()

@app.get("/")
def home():
    return{"message": {"Welcome to Where to live 1.0 "}}
