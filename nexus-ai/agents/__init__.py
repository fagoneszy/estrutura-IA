"""agents/__init__.py
Registra todos os agentes disponíveis no sistema Nexus AI.
"""

from agents.coder_agent import CoderAgent
from agents.researcher_agent import ResearcherAgent
from agents.architect_agent import ArchitectAgent
from agents.optimizer_agent import OptimizerAgent
from agents.debugger_agent import DebuggerAgent
from agents.memory_agent import MemoryAgent
from agents.self_improvement_agent import SelfImprovementAgent
from agents.automation_agent import AutomationAgent

__all__ = [
    "CoderAgent",
    "ResearcherAgent",
    "ArchitectAgent",
    "OptimizerAgent",
    "DebuggerAgent",
    "MemoryAgent",
    "SelfImprovementAgent",
    "AutomationAgent",
]
