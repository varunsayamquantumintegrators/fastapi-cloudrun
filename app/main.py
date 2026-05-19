from fastapi import FastAPI
import os

app = FastAPI(title="Cloud Run Demo")

@app.get("/")
def home():
    return {"message": "Hello from FastAPI on Cloud Run"}

@app.get("/health")
def health():
    return {"status": "healthy"}