"""
Base LLM Provider Interface
Defines the standard contract for pluggable LLMs (Gemini, OpenAI, Claude, Local).
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional


class MissingAPIKeyError(Exception):
    """Raised when an API key is missing or not configured."""
    pass


class BaseLLMProvider(ABC):
    """Abstract base class for all clinical LLM backends."""

    def __init__(self, api_key: str = "", model: str = "", temperature: float = 0.2):
        self.api_key = api_key.strip()
        self.model = model
        self.temperature = temperature

    @abstractmethod
    def generate_response(
        self,
        query: str,
        context_chunks: List[Any],
        system_prompt: Optional[str] = None,
        temperature: Optional[float] = None
    ) -> str:
        """Generates a grounded clinical answer from the provided evidence chunks."""
        pass
