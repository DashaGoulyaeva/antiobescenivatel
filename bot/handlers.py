from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from services.llm_client import LLMClient
from services.ocr_client import OCRClient

_START_TEXT = (
    "Привет! Я антиобесцениватель.\n\n"
    "Пришли мне текст или скриншот с описанием своей работы — "
    "даже самый скромный — и я помогу назвать это своими именами.\n\n"
    "Просто напиши что делала, или отправь скриншот пуша, задачи, заметки."
)

_HELP_TEXT = (
    "Что можно прислать:\n\n"
    "• Текст — напиши, что ты делаешь или сделала.\n"
    '  Например: «я написала пуш для приложения»\n\n'
    "• Скриншот — фото экрана с пуш-уведомлением, заметкой, "
    "текстом задачи или чем угодно связанным с твоей работой\n\n"
    "Я извлеку смысл и верну три варианта:\n"
    "— для портфолио\n"
    "— для резюме\n"
    "— объяснение ценности своими словами"
)

_ABOUT_TEXT = (
    "Антиобесцениватель — инструмент против профессионального самоуничижения.\n\n"
    "Мы часто говорим о своей работе так, будто это «ничего особенного»: "
    "«просто написала текст», «ну я редактор, пушики делаю». "
    "Но за каждой такой задачей стоит реальная компетенция, "
    "которая влияет на продукт, пользователей и бизнес.\n\n"
    "Этот бот помогает называть свою работу своими именами — "
    "спокойно, точно и профессионально.\n\n"
    "Без пафоса. Без выдумок. Только то, что есть на самом деле."
)


def setup_handlers(llm: LLMClient, ocr: OCRClient) -> Router:
    router = Router()

    @router.message(CommandStart())
    async def cmd_start(message: Message) -> None:
        await message.answer(_START_TEXT)

    @router.message(Command("help"))
    async def cmd_help(message: Message) -> None:
        await message.answer(_HELP_TEXT)

    @router.message(Command("about"))
    async def cmd_about(message: Message) -> None:
        await message.answer(_ABOUT_TEXT)

    @router.message(F.photo)
    async def handle_photo(message: Message) -> None:
        await message.answer("Получила скриншот, читаю текст...")

        photo = message.photo[-1]  # highest resolution variant
        file = await message.bot.get_file(photo.file_id)
        image_data = await message.bot.download_file(file.file_path)
        image_bytes = image_data.getvalue()

        try:
            extracted = await ocr.extract_text(image_bytes, mime_type="image/jpeg")
        except Exception as exc:
            await message.answer(f"Не удалось прочитать текст со скриншота:\n{exc}")
            return

        if not extracted.strip():
            await message.answer(
                "На скриншоте не нашла текста. "
                "Попробуй прислать описание текстом напрямую."
            )
            return

        await message.answer("Текст нашла, думаю...")

        try:
            result = await llm.generate(extracted, source="image")
        except Exception as exc:
            await message.answer(f"Ошибка при генерации:\n{exc}")
            return

        await message.answer(result)

    @router.message(F.text)
    async def handle_text(message: Message) -> None:
        user_text = (message.text or "").strip()
        if not user_text:
            return

        await message.answer("Думаю...")

        try:
            result = await llm.generate(user_text, source="text")
        except Exception as exc:
            await message.answer(f"Ошибка при генерации:\n{exc}")
            return

        await message.answer(result)

    return router
