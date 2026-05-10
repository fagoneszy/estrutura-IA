"""agents/memory_agent.py
MemoryAgent - gerencia memória contextual e vetorial.
"""

from typing import Any, Dict, List, Optional
from core.models import AgentType
from agents.base_agent import BaseAgent
from core.logger import logger


class MemoryAgent(BaseAgent):
    """Agente especializado em gerenciamento de memória."""

    def __init__(self):
        super().__init__(
            name="Memory",
            agent_type=AgentType.MEMORY,
            description="Gerencia memória contextual"
        )
        self.memories: List[Dict] = []

    def think(self, prompt: str) -> str:
        return f"[Memory] Consultando memória: {prompt}"

    async def execute(self, task_data: Dict[str, Any]) -> Any:
        """Executa operações de memória."""
        action = task_data.get("action", "store")

        if action == "store":
            result = await self._store_memory(task_data)
        elif action == "retrieve":
            result = await self._retrieve_memory(task_data)
        elif action == "list":
            result = await self._list_memories()
        else:
            result = {"error": "Ação não reconhecida"}

        logger.info(f"[Memory] Operação: {action}")
        return result

    async def _store_memory(self, task_data: Dict[str, Any]) -> Dict:
        """Armazena memória."""
        content = task_data.get("content", "")
        memory = {
            "id": f"mem_{len(self.memories)}",
            "content": content,
            "timestamp": str(__import__("datetime").datetime.utcnow())
        }
        self.memories.append(memory)
        return {"stored": True, "id": memory["id"]}

    async def _retrieve_memory(self, task_data: Dict[str, Any]) -> Dict:
        """Recupera memória por query."""
        query = task_data.get("query", "")
        results = [m for m in self.memories if query in m.get("content", "")]
        return {"results": results, "count": len(results)}

    async def _list_memories(self) -> Dict:
        """Lista todas as memórias."""
        return {"memories": self.memories, "total": len(self.memories)}
