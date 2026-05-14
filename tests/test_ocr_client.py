import pytest
from unittest.mock import AsyncMock, MagicMock, patch

from core.config import Config
from services.ocr_client import YandexVisionOCR

FAKE_CONFIG = Config(
    telegram_token="tg-token",
    yandex_folder_id="folder123",
    yandex_api_key="api-key-abc",
)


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
async def test_extract_text_joins_lines_from_blocks():
    body = {
        "textAnnotation": {
            "blocks": [
                {"lines": [{"text": "Первая строка"}, {"text": "Вторая строка"}]},
                {"lines": [{"text": "Третья строка"}]},
            ]
        }
    }
    mock_client = _make_mock_client(body)
    with patch("services.ocr_client.httpx.AsyncClient", return_value=mock_client):
        ocr = YandexVisionOCR(FAKE_CONFIG)
        result = await ocr.extract_text(b"fake-image")

    assert result == "Первая строка\nВторая строка\nТретья строка"


@pytest.mark.asyncio
async def test_extract_text_prefers_full_text_field():
    body = {
        "textAnnotation": {
            "fullText": "Полный текст одной строкой",
            "blocks": [{"lines": [{"text": "Строка из блока"}]}],
        }
    }
    mock_client = _make_mock_client(body)
    with patch("services.ocr_client.httpx.AsyncClient", return_value=mock_client):
        ocr = YandexVisionOCR(FAKE_CONFIG)
        result = await ocr.extract_text(b"fake-image")

    assert result == "Полный текст одной строкой"


@pytest.mark.asyncio
async def test_extract_text_empty_blocks_returns_empty_string():
    body = {"textAnnotation": {"blocks": []}}
    mock_client = _make_mock_client(body)
    with patch("services.ocr_client.httpx.AsyncClient", return_value=mock_client):
        ocr = YandexVisionOCR(FAKE_CONFIG)
        result = await ocr.extract_text(b"fake-image")

    assert result == ""


@pytest.mark.asyncio
async def test_extract_text_handles_result_wrapper():
    """Some API versions wrap textAnnotation inside a 'result' key."""
    body = {
        "result": {
            "textAnnotation": {
                "fullText": "Обёрнутый текст",
                "blocks": [],
            }
        }
    }
    mock_client = _make_mock_client(body)
    with patch("services.ocr_client.httpx.AsyncClient", return_value=mock_client):
        ocr = YandexVisionOCR(FAKE_CONFIG)
        result = await ocr.extract_text(b"fake-image")

    assert result == "Обёрнутый текст"
