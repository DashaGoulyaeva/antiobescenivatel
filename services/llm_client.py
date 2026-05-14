from abc import ABC, abstractmethod

import httpx

from core.config import Config
from core.prompts import SYSTEM_PROMPT, build_user_message


class LLMClient(ABC):
    @abstractmethod
    async def generate(self, user_input: str, source: str = "text") -> str:
        """Transform a self-deprecating work description into professional copy."""
        ...


class YandexGPTClient(LLMClient):
    _endpoint = "https://llm.api.cloud.yandex.net/foundationModels/v1/completion"

    def __init__(self, config: Config) -> None:
        self._config = config

    async def generate(self, user_input: str, source: str = "text") -> str:
        model_uri = (
            f"gpt://{self._config.yandex_folder_id}"
            f"/{self._config.yandex_model}"
            f"/{self._config.yandex_model_version}"
        )
        payload = {
            "modelUri": model_uri,
            "completionOptions": {
                "stream": False,
                "temperature": self._config.temperature,
                "maxTokens": str(self._config.max_tokens),
            },
            "messages": [
                {"role": "system", "text": SYSTEM_PROMPT},
                {"role": "user", "text": build_user_message(user_input, source)},
            ],
        }
        headers = {
            "Authorization": f"Api-Key {self._config.yandex_api_key}",
            "Content-Type": "application/json",
        }

        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(self._endpoint, json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()

        return data["result"]["alternatives"][0]["message"]["text"]
