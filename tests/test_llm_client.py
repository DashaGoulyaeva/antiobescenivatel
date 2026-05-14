import pytest
from unittest.mock import AsyncMock, MagicMock, patch

from core.config import Config
from services.llm_client import YandexGPTClient

FAKE_CONFIG = Config(
    telegram_token="tg-token",
    yandex_folder_id="folder123",
    yandex_api_key="api-key-abc",
)

FAKE_RESPONSE = {
    "result": {
        "alternatives": [
            {"message": {"role": "assistant", "text": "Профессиональный ответ."}}
        ]
    }
}


def _make_mock_client(json_body: dict) -> AsyncMock:
    mock_response = MagicMock()
    mock_response.raise_for_status = MagicMock()
    mock_response.json.return_value = json_body

    mock_client = AsyncMock()
    mock_client.post = AsyncMock(return_value=mock_response)
    mock_client.__aenter__ = AsyncMock(return_value=mock_client)
    mock_client.__aexit__ = AsyncMock(return_value=False)
    return mock_client


@pytest.mark.asyncio
async def test_generate_returns_llm_text():
    mock_client = _make_mock_client(FAKE_RESPONSE)
    with patch("services.llm_client.httpx.AsyncClient", return_value=mock_client):
        client = YandexGPTClient(FAKE_CONFIG)
        result = await client.generate("я просто пуши пишу")
    assert result == "Профессиональный ответ."


@pytest.mark.asyncio
async def test_generate_uses_correct_folder_in_model_uri():
    mock_client = _make_mock_client(FAKE_RESPONSE)
    with patch("services.llm_client.httpx.AsyncClient", return_value=mock_client):
        client = YandexGPTClient(FAKE_CONFIG)
        await client.generate("тест")

    payload = mock_client.post.call_args.kwargs["json"]
    assert "folder123" in payload["modelUri"]


@pytest.mark.asyncio
async def test_generate_sends_system_and_user_messages():
    mock_client = _make_mock_client(FAKE_RESPONSE)
    with patch("services.llm_client.httpx.AsyncClient", return_value=mock_client):
        client = YandexGPTClient(FAKE_CONFIG)
        await client.generate("моя задача", source="text")

    payload = mock_client.post.call_args.kwargs["json"]
    roles = [m["role"] for m in payload["messages"]]
    assert "system" in roles
    assert "user" in roles


@pytest.mark.asyncio
async def test_generate_image_source_adds_ocr_note():
    mock_client = _make_mock_client(FAKE_RESPONSE)
    with patch("services.llm_client.httpx.AsyncClient", return_value=mock_client):
        client = YandexGPTClient(FAKE_CONFIG)
        await client.generate("распознанный текст", source="image")

    payload = mock_client.post.call_args.kwargs["json"]
    user_msg = next(m for m in payload["messages"] if m["role"] == "user")
    assert "OCR" in user_msg["text"]
