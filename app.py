from fastapi import FastAPI
from agent import Agent13
app = FastAPI(title="Enterprise-Knowledge-Brain")
agent = Agent13()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
