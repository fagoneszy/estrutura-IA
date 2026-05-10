"""core/models.py
Classes modelo (Pydantic) para agentes, tarefas e memória.
"""

from __future__ import annotations
from enum import Enum
from datetime import datetime
from pydantic import BaseModel, Field, UUID4
from typing import Any, Optional, List, Dict


class AgentStatus(str, Enum):
    IDLE = "idle"
    BUSY = "busy"
    ERROR = "error"
    OFFLINE = "offline"


class AgentType(str, Enum):
    CODER = "coder"
    RESEARCHER = "researcher"
    ARCHITECT = "architect"
    OPTIMIZER = "optimizer"
    DEBUGGER = "debugger"
    MEMORY = "memory"
    SELF_IMPROVEMENT = "self_improvement"
    AUTOMATION = "automation"


class TaskPriority(int, Enum):
    LOW = 1
    NORMAL = 2
    HIGH = 3
    CRITICAL = 4


class TaskStatus(str, Enum):
    PENDING = "pending"
    QUEUED = "queued"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class TaskModel(BaseModel):
    id: str = Field(default_factory=lambda: UUID4().hex[:12])
    name: str
    description: str = ""
    payload: Dict[str, Any] = {}
    priority: TaskPriority = TaskPriority.NORMAL
    status: TaskStatus = TaskStatus.PENDING
    assigned_agent: Optional[str] = None
    result: Any = None
    error: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    retries: int = 0
    max_retries: int = 3

    class Config:
        use_enum_values = True


class AgentModel(BaseModel):
    name: str
    agent_type: AgentType
    status: AgentStatus = AgentStatus.IDLE
    current_task: Optional[str] = None
    tasks_completed: int = 0
    tasks_failed: int = 0
    created_at: datetime = Field(default_factory=datetime.utcnow)
    last_heartbeat: Optional[datetime] = None
    metadata: Dict[str, Any] = {}


class MemoryEntry(BaseModel):
    id: str = Field(default_factory=lambda: UUID4().hex[:12])
    content: str
    embedding: Optional[List[float]] = None
    metadata: Dict[str, Any] = {}
    created_at: datetime = Field(default_factory=datetime.utcnow)
    access_count: int = 0
    source: str = "system"


class ModelResponse(BaseModel):
    content: str
    model_used: str
    tokens_used: int = 0
    latency_ms: float = 0.0
    finish_reason: str = ""