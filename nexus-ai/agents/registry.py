"""agents/registry.py
Gerencia todos os agentes registrados no sistema.
"""

from typing import Dict, Any
from agents.base_agent import BaseAgent
from agents.coder_agent import CoderAgent
from agents.researcher_agent import ResearcherAgent
from agents.architect_agent import ArchitectAgent
from agents.optimizer_agent import OptimizerAgent
from agents.debugger_agent import DebuggerAgent
from agents.memory_agent import MemoryAgent
from agents.self_improvement_agent import SelfImprovementAgent
from agents.automation_agent import AutomationAgent
from core.logger import logger


class AgentRegistry:
    """Registro central de todos os agentes."""

    def __init__(self):
        self._agents: Dict[str, BaseAgent] = {}

    def register(self, agent: BaseAgent):
        """Registra um agente."""
        self._agents[agent.name] = agent
        logger.info(f"Agente registrado: {agent.name}")

    def get_agent(self, name: str) -> BaseAgent | None:
        """Retorna agente pelo nome."""
        return self._agents.get(name)

    def list_agents(self) -> list[Dict[str, Any]]:
        """Lista todos os agentes."""
        return [agent.get_status() for agent in self._agents.values()]

    def get_all(self) -> Dict[str, BaseAgent]:
        """Retorna todos os agentes."""
        return self._agents

    async def load_all(self):
        """Carrega todos os agentes registrados."""
        agents = [
            CoderAgent(),
            ResearcherAgent(),
            ArchitectAgent(),
            OptimizerAgent(),
            DebuggerAgent(),
            MemoryAgent(),
            SelfImprovementAgent(),
            AutomationAgent(),
        ]
        for agent in agents:
            self.register(agent)
            await agent.start()
        logger.info(f"{len(agents)} agentes carregados")

    async def shutdown_all(self):
        """Desliga todos os agentes."""
        for agent in self._agents.values():
            await agent.stop()
        logger.info("Todos os agentes desligados")
