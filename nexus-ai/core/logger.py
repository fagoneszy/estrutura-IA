"""core/logger.py
Sistema de logging avançado com múltiplos handlers, rotação de arquivos
e formatação colorida para terminal.
"""

import logging
import sys
import os
from logging.handlers import RotatingFileHandler
from pathlib import Path
from datetime import datetime

from core.config import settings


class NexusFormatter(logging.Formatter):
    """Formatter com cores ANSI para saída no terminal."""

    COLORS = {
        "DEBUG": "\033[94m",     # Azul
        "INFO": "\033[92m",      # Verde
        "WARNING": "\033[93m",   # Amarelo
        "ERROR": "\033[91m",     # Vermelho
        "CRITICAL": "\033[95m",  # Magenta
    }
    RESET = "\033[0m"
    BOLD = "\033[1m"

    def format(self, record: logging.LogRecord) -> str:
        timestamp = datetime.fromtimestamp(record.created).strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
        color = self.COLORS.get(record.levelname, "")
        level = f"{color}{record.levelname:<8}{self.RESET}"
        module = f"{self.BOLD}{record.name}{self.RESET}"
        message = record.getMessage()
        return f"[{timestamp}] {level} | {module} | {message}"


class NexusLogger:
    """Logger singleton com handlers de arquivo e console."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        self.logger = self._build_logger()

    def _build_logger(self) -> logging.Logger:
        root = logging.getLogger("nexus_ai")
        root.setLevel(getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO))
        root.handlers.clear()

        # Handler de console com cores
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(NexusFormatter())
        root.addHandler(console_handler)

        # Handler de arquivo com rotação (100 MB, 5 backups)
        log_file = settings.LOG_DIR / "nexus_ai.log"
        file_handler = RotatingFileHandler(
            filename=log_file,
            maxBytes=100 * 1024 * 1024,
            backupCount=5,
            encoding="utf-8",
        )
        file_formatter = logging.Formatter(
            "[%(asctime)s] %(levelname)-8s | %(name)s | %(funcName)s:%(lineno)d | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        file_handler.setFormatter(file_formatter)
        root.addHandler(file_handler)

        return root

    def get_logger(self, name: str = "nexus_ai") -> logging.Logger:
        return logging.getLogger(f"nexus_ai.{name}")


# Instância global
nexus_logger = NexusLogger()
logger = nexus_logger.logger


def get_logger(name: str = "nexus_ai") -> logging.Logger:
    """Retorna um logger filho configurado."""
    return nexus_logger.get_logger(name)