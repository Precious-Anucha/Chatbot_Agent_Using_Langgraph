from __future__ import annotations

from dotenv import load_dotenv
import os
from dataclasses import dataclass

load_dotenv()

@dataclass(frozen=True)
class AzureOpenAIConfig:
    """Configuration holder for Azure OpenAI."""

    deployment: str
    endpoint: str
    api_version: str
    api_key: str
    temperature: float = 0.0

    @classmethod
    def from_env(cls) -> "AzureOpenAIConfig":
        """Load configuration from environment variables."""

        api_key = os.getenv("AZURE_OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("AZURE_OPENAI_API_KEY environment variable is not set.")

        return cls(
            deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4o"),
            endpoint=os.getenv(
                "AZURE_OPENAI_ENDPOINT",
                "https://job-recommender-system.openai.azure.com/",
            ),
            api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-12-01-preview"),
            api_key=api_key,
            temperature=float(os.getenv("AZURE_OPENAI_TEMPERATURE", "0")),
        )
