import asyncio
import uuid
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from crew import run_crew

app = FastAPI(title="Cynaris Multi-Agent Market Research API")
tasks = {}


class CrewRequest(BaseModel):
    topic: str = Field(..., min_length=3, max_length=500)


@app.get("/health")
def health():
    return {"status": "ok", "model": "best_model"}


async def execute_crew(task_id: str, topic: str):
    try:
        report = await asyncio.to_thread(run_crew, topic)
        tasks[task_id] = {"status": "completed", "topic": topic, "report": report}
    except Exception as exc:
        tasks[task_id] = {"status": "failed", "topic": topic, "error": str(exc)}


@app.post("/run-crew", status_code=202)
async def run_market_research(payload: CrewRequest):
    task_id = str(uuid.uuid4())
    tasks[task_id] = {"status": "running", "topic": payload.topic}
    asyncio.create_task(execute_crew(task_id, payload.topic))
    return {"task_id": task_id, "status": "running"}


@app.get("/tasks/{task_id}")
async def get_task(task_id: str):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task ID not found")
    return tasks[task_id]
