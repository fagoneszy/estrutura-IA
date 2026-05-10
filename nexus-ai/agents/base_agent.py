"""agents/base_agent.py
Base agent class - todos os agentes herdam desta classe.
"""

from abc import ABC, abstractmethod
from typing import Any, Optional, Dict
from datetime import datetime
import asyncio

from core.models import AgentStatus, AgentType
from core.logger import logger


class BaseAgent(ABC):
    """Classe base para todos os agentes do Nexus AI."""

    def __init__(self, name: str, agent_type: AgentType, description: str = ""):
        self.name = name
        self.agent_type = agent_type
        self.description = description
        self.status = AgentStatus.IDLE
        self.current_task = None
        self.tasks_completed = 0
        self.tasks_failed = 0
        self.created_at = datetime.utcnow()
        self.last_heartbeat = None
        self.metadata: Dict[str, Any] = {}

    @abstractmethod
    async def execute(self, task_data: Dict[str, Any]) -> Any:
        """Executa a tarefa principal do agente."""
        pass

    @abstractmethod
    def think(self, prompt: str) -> str:
        """Processa pensamento do agente."""
        pass

    async def start(self):
        """Inicia o agente."""
        self.status = AgentStatus.IDLE
        logger.info(f"Agente [{self.name}] iniciado")

    async def stop(self):
        """Para o agente."""
        self.status = AgentStatus.OFFLINE
        logger.info(f"Agente [{self.name}] parado")

    async def heartbeat(self):
        """Atualiza timestamp de heartbeat."""
        self.last_heartbeat = datetime.utcnow()

    async def handle_task(self, task_id: str, task_data: Dict[str, Any]) -> Any:
        """Encapsula a execução de tarefa com controle de erro."""
        self.status = AgentStatus.BUSY
        self.current_task = task_id
        try:
            result = await self.execute(task_data)
            self.tasks_completed += 1
            self.status = AgentStatus.IDLE
            return result
        except Exception as e:
            self.tasks_failed += 1
            self.status = AgentStatus.ERROR
            logger.error(f"Erro no agente [{self.name}]: {e}")
            raise
        finally:
            self.current_task = None
            await self.heartbeat()

    def get_status(self) -> Dict[str, Any]:
        """Retorna status atual do agente."""
        return {
            "name": self.name,
            "type": self.agent_type.value,
            "status": self.status.value,
            "current_task": self.current_task,
            "completed": self.tasks_completed,
            "failed": self.tasks_failed,
            "last_heartbeat": self.last_heartbeat.isoformat() if self.last_heartbeat else None,
        }