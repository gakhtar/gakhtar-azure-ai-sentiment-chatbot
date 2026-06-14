"""Configuration helpers for the Azure AI sentiment chatbot."""

from __future__ import annotations

import os
from dataclasses import dataclass

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover
    load_dotenv = None


@dataclass(frozen=True)
class AzureLanguageConfig:
    """Stores Azure AI Language connection settings."""

    endpoint: str
    key: str

    @property
    def is_configured(self) -> bool:
        return bool(self.endpoint and self.key)


def load_config() -> AzureLanguageConfig:
    """Load configuration from environment variables or a local .env file."""
    if load_dotenv is not None:
        load_dotenv()

    return AzureLanguageConfig(
        endpoint=os.getenv("AZURE_LANGUAGE_ENDPOINT", "").strip(),
        key=os.getenv("AZURE_LANGUAGE_KEY", "").strip(),
    )
