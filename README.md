# Антиобесцениватель

Telegram-бот, который превращает самообесценивающие описания работы в спокойные профессиональные формулировки для портфолио, резюме и самопрезентации.

**Пример:**

> Вход: «ну я просто редактор, пушики пишу продуктовые»

> Выход — три варианта:
> - **Для портфолио:** Разработала пользовательскую коммуникацию для мобильного продукта...
> - **Для резюме:** Создавала push-уведомления с учётом мотивации пользователя и ограничений формата
> - **Чтобы не обесценивать:** Короткий текст в пуше — это не «просто слова»...

---

## Возможности

- Принимает **текстовые сообщения** и **скриншоты**
- Извлекает текст из изображений через **Yandex Vision OCR**
- Генерирует три варианта переформулировки через **YandexGPT**
- Архитектура готова к расширению: задачи, финансы, заметки

---

## Требования

- Python 3.11+
- Аккаунт в [Yandex Cloud](https://cloud.yandex.ru)
- Telegram-бот (токен от @BotFather)

---

## Установка и запуск

### 1. Клонируй репозиторий

```bash
git clone https://github.com/DashaGoulyaeva/antiobescenivatель.git
cd antiobescenivatel
```

### 2. Создай виртуальное окружение

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

### 3. Установи зависимости

```bash
pip install -r requirements.txt
```

### 4. Настрой переменные окружения

```bash
cp .env.example .env
```

Отредактируй `.env` — см. раздел «Переменные окружения» ниже.

### 5. Запусти бота

```bash
python main.py
```

---

## Переменные окружения

| Переменная | Обязательная | Описание |
|---|---|---|
| `TELEGRAM_BOT_TOKEN` | ✅ | Токен бота от @BotFather |
| `YANDEX_FOLDER_ID` | ✅ | ID каталога в Yandex Cloud |
| `YANDEX_API_KEY` | ✅ | API-ключ сервисного аккаунта |
| `YANDEX_MODEL` | — | Модель (default: `yandexgpt-lite`) |
| `YANDEX_MODEL_VERSION` | — | Версия модели (default: `latest`) |
| `MAX_TOKENS` | — | Макс. токенов в ответе (default: `2000`) |
| `TEMPERATURE` | — | Температура генерации (default: `0.4`) |

---

## Как получить токены

### Telegram Bot Token

1. Открой [@BotFather](https://t.me/BotFather) в Telegram
2. Отправь `/newbot`
3. Задай имя и username бота
4. Скопируй токен вида `7123456789:AAF...`

### Yandex Cloud (YANDEX_FOLDER_ID + YANDEX_API_KEY)

1. Зарегистрируйся на [cloud.yandex.ru](https://cloud.yandex.ru)
2. Создай **каталог** (Облако → Создать каталог)
3. Скопируй **ID каталога** — это `YANDEX_FOLDER_ID`
4. В IAM → Сервисные аккаунты → создай аккаунт с ролями:
   - `ai.languageModels.user` — для YandexGPT
   - `ai.vision.user` — для OCR
5. Для этого аккаунта создай **API-ключ** (вкладка «API-ключи»)
6. Скопируй секретную часть — это `YANDEX_API_KEY`

> **Важно:** API-ключ показывается один раз при создании. Сохрани сразу.

---

## Тесты

```bash
pytest
```

Тесты покрывают:
- генерацию промптов
- LLM-клиент (с мок-ответом)
- OCR-клиент (с мок-ответом)

Реальные API не вызываются — всё на моках.

---

## Деплой

### Вариант 1: сервер / VPS

```bash
# На сервере
git clone ...
pip install -r requirements.txt
cp .env.example .env && nano .env
python main.py
```

Для фонового запуска:

```bash
nohup python main.py &
# или через systemd / screen / tmux
```

### Вариант 2: Docker

```bash
docker build -t antiobescenivatel .
docker run --env-file .env antiobescenivatel
```

---

## Структура проекта

```
├── bot/
│   └── handlers.py       # Telegram-хэндлеры
├── core/
│   ├── config.py         # Конфигурация из .env
│   └── prompts.py        # Системный промпт и шаблоны
├── services/
│   ├── llm_client.py     # Абстракция + YandexGPT
│   └── ocr_client.py     # Абстракция + Yandex Vision OCR
├── tests/
│   ├── test_prompts.py
│   ├── test_llm_client.py
│   └── test_ocr_client.py
├── main.py               # Точка входа
├── .env.example
├── requirements.txt
└── Dockerfile
```

---

## Команды бота

| Команда | Описание |
|---|---|
| `/start` | Приветствие и краткое объяснение |
| `/help` | Что можно прислать |
| `/about` | Идея антиобесценивателя |

---

## Планы на будущее

Этот бот — часть персонального ассистента. В дорожной карте:
- Задачи и напоминания
- Заметки и база достижений
- Финансовый трекер
- Планирование

Архитектура (`core/`, `services/`, `bot/`) уже готова к этому расширению.
