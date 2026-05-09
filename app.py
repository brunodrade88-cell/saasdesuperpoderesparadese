from fastapi import FastAPI
from pydantic import BaseModel, Field
from datetime import datetime
from typing import List
import os, json

app = FastAPI(title="Superdev Powers SaaS")

class Superpower(BaseModel):
    name: str
    description: str

class Developer(BaseModel):
    id: int
    name: str
    acquired_powers: List[Superpower] = Field(default_factory=list)

developers_db = [
    Developer(id=1, name="Alice"),
    Developer(id=2, name="Bob")
]

superpowers_db = [
    Superpower(name="Code Vision", description="See code in 4D."),
    Superpower(name="Bug Whispering", description="Communicate with bugs to understand their motives.")
]

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.get("/developers", response_model=List[Developer])
async def list_developers():
    return developers_db

@app.post("/developers/{developer_id}/acquire-power")
async def acquire_superpower(developer_id: int, power: Superpower):
    developer = next((dev for dev in developers_db if dev.id == developer_id), None)
    if developer:
        developer.acquired_powers.append(power)
        return {"msg": f"{developer.name} acquired {power.name}"}
    return {"error": "Developer not found"}, 404

@app.get("/superpowers", response_model=List[Superpower])
async def list_superpowers():
    return superpowers_db

@app.get("/developers/{developer_id}", response_model=Developer)
async def get_developer(developer_id: int):
    developer = next((dev for dev in developers_db if dev.id == developer_id), None)
    if developer:
        return developer
    return {"error": "Developer not found"}, 404