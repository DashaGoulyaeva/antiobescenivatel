import asyncio
import logging

from aiogram import Bot, Dispatcher

from bot.handlers import setup_handlers
from core.config import load_config
from services.llm_client import YandexGPTClient
from services.ocr_client import YandexVisionOCR

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


async def main() -> None:
    config = load_config()

    llm = YandexGPTClient(config)
    ocr = YandexVisionOCR(config)

    bot = Bot(token=config.telegram_token)
    dp = Dispatcher()
    dp.include_router(setup_handlers(llm, ocr))

    logger.info("Starting bot...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
