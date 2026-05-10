"""agents/debugger_agent.py
DebuggerAgent - detecta e corrige bugs.
"""

from typing import Any, Dict
from core.models import AgentType
from agents.base_agent import BaseAgent
from core.logger import logger


class DebuggerAgent(BaseAgent):
    """Agente especializado em debug e correção de erros."""

    def __init__(self):
        super().__init__(
            name="Debugger",
            agent_type=AgentType.DEBUGGER,
            description="Detecta e corrige bugs"
        )

    def think(self, prompt: str) -> str:
        return f"[Debugger] Analisando: {prompt}"

    async def execute(self, task_data: Dict[str, Any]) -> Any:
        """Executa debug."""
        error_log = task_data.get("error", "")
        code = task_data.get("code", "")

        analysis = {
            "error": error_log,
            "likely_cause": "Null reference ou variável não inicializada",
            "fix": "Verificar inicialização de variáveis antes do uso",
            "suggestions": [
                "Adicionar validação de input",
                "Implementar tratamento de exceção",
                "Adicionar logs detalhados"
            ]
        }
        logger.info(f"[Debugger] Análise concluída")
        return analysis
