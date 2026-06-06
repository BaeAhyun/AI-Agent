from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, HttpUrl
from pydantic_settings import BaseSettings, SettingsConfigDict


def default_db_url() -> str:
    project_root = Path(__file__).resolve().parents[3]
    return f"sqlite:///{(project_root / 'data' / 'myoyeon.db').as_posix()}"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=("../.env", ".env"),
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = "묘연"
    api_prefix: str = "/api"
    ollama_base_url: HttpUrl = HttpUrl("http://localhost:11434")
    model_name: str = "qwen2.5:7b"
    db_url: str = Field(default_factory=default_db_url)
    llm_timeout_seconds: float = Field(default=120, ge=1, le=600)
    llm_conversation_temperature: float = Field(default=0.7, ge=0, le=2)
    llm_json_temperature: float = Field(default=0.1, ge=0, le=1)
    simulation_seed: int = 42
    max_rounds_per_day: int = Field(default=12, ge=1, le=100)
    max_memories_per_agent: int = Field(default=30, ge=1, le=500)
    log_level: str = "INFO"
    host: Literal["127.0.0.1", "localhost"] = "127.0.0.1"
    port: int = Field(default=8000, ge=1024, le=65535)
    ui_language: Literal["ko", "en"] = "ko"
    dialogue_language: Literal["ko", "en"] = "ko"


@lru_cache
def get_settings() -> Settings:
    return Settings()
