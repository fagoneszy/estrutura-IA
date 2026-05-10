"""core/api.py
FastAPI entrypoint for Nexus AI.
Exposes endpoints para:
- /ping   → health check
- /tasks  → listar, criar e gerenciar tarefas
- /agents → controlar agentes (start/stop/status)
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import List, Dict, Any


app = FastAPI(title="Nexus AI", version="0.1.0")

scheduler = NexusScheduler()
registry = AgentRegistry()

# ---------- Models ----------
class TaskCreate(BaseModel):
    name: str
    payload: Dict[str, Any] = {}

class TaskStatus(BaseModel):
    id: str
    name: str
    status: str
    result: Any = None

class AgentCommand(BaseModel):
    name: str
    action: str  # start | stop | status

# ---------- Health ----------
@app.get("/ping", tags=["health"])
async def ping():
    return {"status": "alive", "timestamp": __import__("time").time()}

# NOTE: Task and Agent management routes were removed because no consumer uses them in this project.


# ---------- Startup / Shutdown ----------
@app.on_event("startup")
async def on_startup():
    logger.info("Nexus AI API initializing …")
    await registry.load_all()

@app.on_event("shutdown")
async def on_shutdown():
    logger.info("Nexus AI API shutting down …")
    await registry.shutdown_all()
