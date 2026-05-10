"""core/config.py
Carrega variáveis de ambiente usando python-dotenv e pydantic-settings.
"""

import os
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent

class Settings(BaseSettings):
    # API keys
    OPENAI_API_KEY: str = ""
    OPENROUTER_API_KEY: str = ""
    # Default model list (ordered by priority)
    MODEL_PRIORITY: list[str] = ["llama3-70b", "mixtral-8x7b", "gpt-4o"]
    # Misc
    LOG_LEVEL: str = "INFO"
    # Paths
    LOG_DIR: Path = BASE_DIR / "logs"
    MEMORY_DB: Path = BASE_DIR / "data" / "memory.sqlite"
    CHROMA_DB_PATH: Path = BASE_DIR / "data" / "chroma"

    model_config = SettingsConfigDict(env_file=BASE_DIR / ".env", env_file_encoding="utf-8")

# Carrega as configurações ao importar o módulo
settings = Settings()

# Garante que diretórios essenciais existam
os.makedirs(settings.LOG_DIR, exist_ok=True)
os.makedirs(settings.MEMORY_DB.parent, exist_ok=True)
os.makedirs(settings.CHROMA_DB_PATH, exist_ok=True)
