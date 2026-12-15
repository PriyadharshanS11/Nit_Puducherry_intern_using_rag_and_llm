"""
LLM Provider Factory & Config Manager
Manages configuration loading from config.json and instantiates the active LLM provider.
"""

import os
import json
from typing import Dict, Any, Optional

from Pipeline.llm.base import BaseLLMProvider, MissingAPIKeyError
from Pipeline.llm.gemini import GeminiProvider

CONFIG_FILE_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "config.json"))


def load_app_config() -> Dict[str, Any]:
    """Loads configuration from config.json."""
    if not os.path.exists(CONFIG_FILE_PATH):
        default_cfg = {
            "llm": {
                "active_provider": "gemini",
                "providers": {
                    "gemini": {
                        "api_key": "",
                        "model": "gemini-1.5-flash",
                        "temperature": 0.2
                    }
                }
            },
            "retrieval": {
                "default_mode": "rl",
                "default_k": 5
            }
        }
        with open(CONFIG_FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(default_cfg, f, indent=2)
        return default_cfg

    with open(CONFIG_FILE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_app_config(cfg: Dict[str, Any]):
    """Persists updated configuration back to config.json."""
    with open(CONFIG_FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2)


class LLMFactory:
    """Instantiates the appropriate LLM provider based on config.json."""

    @staticmethod
    def get_provider(
        provider_name: Optional[str] = None,
        override_api_key: Optional[str] = None,
        override_model: Optional[str] = None,
        override_temperature: Optional[float] = None
    ) -> BaseLLMProvider:
        cfg = load_app_config()
        llm_cfg = cfg.get("llm", {})
        active = (provider_name or llm_cfg.get("active_provider", "gemini")).lower()
        providers = llm_cfg.get("providers", {})

        p_info = providers.get(active, {})
        api_key = (override_api_key if override_api_key is not None else p_info.get("api_key", "")).strip()
        model = override_model or p_info.get("model", "gemini-1.5-flash")
        temp = override_temperature if override_temperature is not None else p_info.get("temperature", 0.2)

        if active == "gemini":
            return GeminiProvider(api_key=api_key, model=model, temperature=temp)
        elif active in ["openai", "claude", "local"]:
            raise NotImplementedError(
                f"Provider '{active}' is configured in config.json as an extensible slot for future experiments. Currently active provider is Gemini."
            )
        else:
            raise ValueError(f"Unknown LLM provider '{active}'. Supported: 'gemini', 'openai', 'claude'.")
