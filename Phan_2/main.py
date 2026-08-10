from fastapi import FastAPI, HTTPException, status, Depends
from database import Base, get_db
from schemas import APIResponse, DishUpdate

app = FastAPI()

# Base.metadata.create_all(get_db)

@app.get('/dishes')
def get_dish():
    