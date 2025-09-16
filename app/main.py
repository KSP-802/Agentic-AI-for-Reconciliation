from fastapi import FastAPI
from app.agent.graph import run_agent

app = FastAPI()

@app.post("/chat")
def chat(q: str):
    return run_agent(q)