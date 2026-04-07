from fastapi import FastAPI
from pydantic import BaseModel
from agent import run_agent

app = FastAPI()


class QueryRequest(BaseModel):
    query: str


@app.get("/")
def home():
    return {"message": "Agentic AI is running"}


@app.post("/simple-agent")
def agent_api(request: QueryRequest):
    result = run_agent(request.query)
    return {"result": result}