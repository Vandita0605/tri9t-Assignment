from fastapi import FastAPI
import json

app = FastAPI(
    title="CT200 Manual Comparison API",
    description="API for parsing and comparing CT200 manual versions.",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "CT200 Manual Comparison API is running!"
    }

@app.get("/compare")
def compare():

    with open("comparison.json", "r") as file:
        data = json.load(file)

    return data