from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

from Graph.workflow import build_graph

load_dotenv()

# Build the LangGraph workflow once when the server starts
graph = build_graph()

app = FastAPI(title="Multi-Agent Technical Assistant")


class Query(BaseModel):
    query: str


@app.get("/")
def home():
    return FileResponse("static/index.html")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask(data: Query):
    if not data.query.strip():
        raise HTTPException(status_code=400, detail="Query is empty")

    try:
        result = graph.invoke({"user_query": data.query})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {
        "route": result["route"],  # knowledge / coding / both
        "answer": result["final_answer"],
    }
