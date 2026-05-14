import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    telegram_token: str
    yandex_folder_id: str
    yandex_api_key: str
    yandex_model: str = "yandexgpt-lite"
    yandex_model_version: str = "latest"
    max_tokens: int = 2000
    temperature: float = 0.4


def load_config() -> Config:
    token = os.getenv("TELEGRAM_BOT_TOKEN", "")
    folder_id = os.getenv("YANDEX_FOLDER_ID", "")
    api_key = os.getenv("YANDEX_API_KEY", "")

    missing = [
        name
        for name, val in [
            ("TELEGRAM_BOT_TOKEN", token),
            ("YANDEX_FOLDER_ID", folder_id),
            ("YANDEX_API_KEY", api_key),
        ]
        if not val
    ]
    if missing:
        raise ValueError(f"Missing required environment variables: {', '.join(missing)}")

    return Config(
        telegram_token=token,
        yandex_folder_id=folder_id,
        yandex_api_key=api_key,
        yandex_model=os.getenv("YANDEX_MODEL", "yandexgpt-lite"),
        yandex_model_version=os.getenv("YANDEX_MODEL_VERSION", "latest"),
        max_tokens=int(os.getenv("MAX_TOKENS", "2000")),
        temperature=float(os.getenv("TEMPERATURE", "0.4")),
    )
