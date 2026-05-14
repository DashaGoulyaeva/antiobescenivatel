import base64
from abc import ABC, abstractmethod

import httpx

from core.config import Config


class OCRClient(ABC):
    @abstractmethod
    async def extract_text(self, image_bytes: bytes, mime_type: str = "image/jpeg") -> str:
        """Return plain text extracted from an image."""
        ...


class YandexVisionOCR(OCRClient):
    _endpoint = "https://ocr.api.cloud.yandex.net/ocr/v1/recognizeText"

    def __init__(self, config: Config) -> None:
        self._config = config

    async def extract_text(self, image_bytes: bytes, mime_type: str = "image/jpeg") -> str:
        encoded = base64.b64encode(image_bytes).decode("utf-8")
        payload = {
            "content": encoded,
            "mimeType": mime_type,
            "languageCodes": ["*"],
            "model": "recognition",
        }
        headers = {
            "Authorization": f"Api-Key {self._config.yandex_api_key}",
            "Content-Type": "application/json",
            "x-folder-id": self._config.yandex_folder_id,
            "x-data-logging-enabled": "false",
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(self._endpoint, json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()

        # API may wrap result in a top-level "result" key or return it directly
        annotation = data.get("textAnnotation") or data.get("result", {}).get(
            "textAnnotation", {}
        )

        # Prefer the pre-joined fullText field when available
        full_text = annotation.get("fullText", "").strip()
        if full_text:
            return full_text

        lines = [
            line.get("text", "").strip()
            for block in annotation.get("blocks", [])
            for line in block.get("lines", [])
        ]
        return "\n".join(line for line in lines if line)
