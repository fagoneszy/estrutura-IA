"""agents/coder_agent.py
CoderAgent - especializado em geração e análise de código.
"""

from typing import Any, Dict
from core.models import AgentType
from agents.base_agent import BaseAgent
from core.logger import logger


class CoderAgent(BaseAgent):
    """Agente especializado em escrever, analisar e modificar código."""

    def __init__(self):
        super().__init__(
            name="Coder",
            agent_type=AgentType.CODER,
            description="Gera e analisa código"
        )

    def think(self, prompt: str) -> str:
        """Processa prompt para geração de código."""
        return f"[Coder] Processando: {prompt}"

    async def execute(self, task_data: Dict[str, Any]) -> Any:
        """Executa tarefa de geração/alteração de código."""
        action = task_data.get("action", "generate")
        code = task_data.get("code", "")
        language = task_data.get("language", "python")

        if action == "generate":
            result = await self._generate_code(task_data)
        elif action == "analyze":
            result = await self._analyze_code(code)
        elif action == "refactor":
            result = await self._refactor_code(code, task_data)
        else:
            result = f"Ação não suportada: {action}"

        logger.info(f"[Coder] Tarefa concluída: {action}")
        return result

    async def _generate_code(self, task_data: Dict[str, Any]) -> str:
        """Gera código com base nos requisitos."""
        prompt = task_data.get("prompt", "")
        language = task_data.get("language", "python")
        template = f"""
# {prompt}
# Gerado por Nexus AI Coder

def main():
    print("Implementação: {prompt}")

if __name__ == "__main__":
    main()
"""
        return {"code": template, "language": language, "prompt": prompt}

    async def _analyze_code(self, code: str) -> Dict[str, Any]:
        """Analisa código e retorna sugestões."""
        issues = []
        if "pass" in code:
            issues.append("Possível código placeholder")
        return {
            "code": code,
            "issues": issues,
            "suggestions": ["Adicionar docstrings", "Implementar testes"],
            "complexity": "medium"
        }

    async def _refactor_code(self, code: str, task_data: Dict[str, Any]) -> str:
        """Refatora código existente."""
        return f"# Refatorado: {code[:100]}..."
