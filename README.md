<div align="center">

<img src="assets/hero.svg" alt="Antiobescenivatel — a Telegram bot that helps you name your work accurately" width="100%"/>

<h1>Antiobescenivatel · Антиобесцениватель</h1>

<p><em>A Telegram bot that turns self-deprecating descriptions of your work into calm, accurate, professional formulations — for portfolios, resumes, and self-presentation.</em></p>

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white"/>
  <img alt="Telegram Bot" src="https://img.shields.io/badge/Telegram-aiogram%203.x-26A5E4?logo=telegram&logoColor=white"/>
  <img alt="LLM" src="https://img.shields.io/badge/LLM-YandexGPT-FFCC00?logo=yandex&logoColor=black"/>
  <img alt="OCR" src="https://img.shields.io/badge/OCR-Yandex%20Vision-FFCC00?logo=yandex&logoColor=black"/>
  <img alt="License" src="https://img.shields.io/badge/License-TBD-lightgrey"/>
  <img alt="Status" src="https://img.shields.io/badge/Status-MVP-blue"/>
</p>

<p>
  <a href="#screenshots"><img alt="Demo" src="https://img.shields.io/badge/▶_Demo-1B2A41?style=for-the-badge"/></a>
  <a href="#installation"><img alt="Installation" src="https://img.shields.io/badge/⚙_Installation-3D8BFD?style=for-the-badge"/></a>
  <a href="#english"><img alt="English" src="https://img.shields.io/badge/🇬🇧_English-555555?style=for-the-badge"/></a>
  <a href="#russian"><img alt="Русский" src="https://img.shields.io/badge/🇷🇺_Русский-555555?style=for-the-badge"/></a>
  <a href="#roadmap"><img alt="Roadmap" src="https://img.shields.io/badge/🗺_Roadmap-1B2A41?style=for-the-badge"/></a>
</p>

</div>

---

<a id="english"></a>

## English version

<sub><b>Navigation</b> · <a href="#what-it-does">What it does</a> · <a href="#why-it-exists">Why it exists</a> · <a href="#example">Example</a> · <a href="#screenshots">Screenshots</a> · <a href="#features">Features</a> · <a href="#architecture">Architecture</a> · <a href="#tech-stack">Tech stack</a> · <a href="#installation">Installation</a> · <a href="#environment-variables">Environment variables</a> · <a href="#usage">Usage</a> · <a href="#testing">Testing</a> · <a href="#roadmap">Roadmap</a> · <a href="#privacy-notes">Privacy</a> · <a href="#contributing">Contributing</a> · <a href="#license">License</a></sub>

<a id="what-it-does"></a>

### What it does

You send the bot a short text or a screenshot of something you made — a push notification, a UX string, a product copy block, a note about a task. The bot extracts the meaning, looks at what you actually did, and gives it back in three calm formulations:

- **For portfolio** — a few sentences in professional context.
- **For resume** — one or two bullet-point lines, action-verb first.
- **Self-worth translation** — a short, human explanation of why this work matters for the user, the product, or the business.

It does not invent companies, metrics, dates, or results. If there isn't enough context, it says so and stays modest.

<a id="why-it-exists"></a>

### Why it exists

A lot of skilled people describe their work as if it's nothing. *"I just wrote a push." "I'm just an editor." "It's not a big deal."* That language is contagious — it slips into resumes, portfolios, salary conversations, and self-image.

This bot is for editors, UX writers, product writers, content designers, marketers, PMs, and anyone whose work is easy to make invisible. It is the opposite of hype: no "revolutionary", no "synergy", no "you're a goddess". Just a steady second opinion that helps you describe your contribution in language adults use.

<a id="example"></a>

### Example

> **Input**
>
> *"just wrote a push notification for an app"*

<table>
<tr>
<th align="left">📁 For portfolio</th>
<td>Designed a concise product communication for a mobile app, taking into account user context, message timing, channel constraints, and the intended behavioral outcome.</td>
</tr>
<tr>
<th align="left">📄 For resume</th>
<td>Created user-facing product communications for mobile app engagement flows.</td>
</tr>
<tr>
<th align="left">💬 Self-worth translation</th>
<td>This is not "just a push". It's a compact product decision: what to say, when to say it, and how to make it useful without adding noise.</td>
</tr>
</table>

<a id="screenshots"></a>

### Screenshots

<table>
<tr>
<td align="center"><b>English flow</b></td>
<td align="center"><b>Russian flow</b></td>
</tr>
<tr>
<td><img src="assets/screenshots/chat-example-en.svg" alt="Chat example (EN): user sends a self-deprecating message, bot replies with three structured formulations" width="100%"/></td>
<td><img src="assets/screenshots/chat-example-ru.svg" alt="Пример чата (RU): пользователь пишет самообесценивающее сообщение, бот отвечает тремя формулировками" width="100%"/></td>
</tr>
</table>

> Screenshots are placeholder mockups generated from the actual bot output format. Real-device screenshots will replace these as the bot stabilizes.

<a id="features"></a>

### Features

- **Text and screenshots** — send a message or a photo; both are processed.
- **OCR for images** — Yandex Vision pulls the text out of a screenshot before the LLM sees it.
- **Three-block output** — portfolio / resume / self-worth, in a fixed format.
- **No fabrication** — the prompt explicitly forbids inventing metrics, companies, or results.
- **Calibrated tone** — no toxic positivity, no hype language, no "you're amazing".
- **Pluggable clients** — `LLMClient` and `OCRClient` are abstract; YandexGPT and Yandex Vision are the default implementations, but swapping them out is a one-class change.
- **Async end-to-end** — `aiogram 3.x` + `httpx.AsyncClient`.

<a id="architecture"></a>

### Architecture

A small, deliberate split. The bot layer only knows how to talk to Telegram; everything semantic lives in `core/` and `services/`.

```
┌────────────────────┐    text / photo    ┌──────────────────┐
│  Telegram client   │  ───────────────▶  │   bot/handlers   │
└────────────────────┘                    └─────────┬────────┘
                                                    │
                       ┌────────────────────────────┼─────────────────────────┐
                       │                            │                         │
                       ▼                            ▼                         ▼
              ┌────────────────┐          ┌──────────────────┐       ┌──────────────────┐
              │  services/ocr  │          │  core/prompts    │       │  services/llm    │
              │  Yandex Vision │ ───────▶ │  system + user   │ ────▶ │  YandexGPT       │
              └────────────────┘          └──────────────────┘       └──────────────────┘
```

<details>
<summary><b>Project layout</b></summary>

```
.
├── bot/
│   └── handlers.py        # Telegram routing: /start, /help, /about, text, photo
├── core/
│   ├── config.py          # Typed config loaded from .env
│   └── prompts.py         # System prompt + user message builder
├── services/
│   ├── llm_client.py      # LLMClient (abstract) + YandexGPTClient
│   └── ocr_client.py      # OCRClient (abstract) + YandexVisionOCR
├── tests/                 # pytest + pytest-asyncio, all mocked
├── main.py                # Entry point: wires config → clients → dispatcher
├── requirements.txt
├── pytest.ini
├── Dockerfile
└── .env.example
```

</details>

<a id="tech-stack"></a>

### Tech stack

| Layer | Choice | Why |
|---|---|---|
| Bot framework | `aiogram` 3.x | Modern, async-native, clean routing. |
| HTTP client | `httpx` | Single async client for both LLM and OCR calls. |
| LLM | YandexGPT (Foundation Models) | Russian-language quality, region availability. |
| OCR | Yandex Vision OCR | Same auth surface as the LLM; multi-language. |
| Config | `python-dotenv` + `dataclass` | Typed, explicit, fails loudly on missing keys. |
| Tests | `pytest` + `pytest-asyncio` | Async-aware, mock-based — no real API calls. |
| Container | `python:3.12-slim` | Small, predictable runtime. |

<a id="installation"></a>

### Installation

**Requirements:** Python 3.11+, a Telegram bot token, a Yandex Cloud account.

```bash
# 1. Clone
git clone https://github.com/DashaGoulyaeva/antiobescenivatel.git
cd antiobescenivatel

# 2. Virtual env
python -m venv .venv
source .venv/bin/activate           # Windows: .venv\Scripts\activate

# 3. Dependencies
pip install -r requirements.txt

# 4. Configuration
cp .env.example .env
# then open .env and fill in your tokens
```

<details>
<summary><b>How to obtain the tokens</b></summary>

**Telegram bot token**

1. Open [@BotFather](https://t.me/BotFather).
2. Send `/newbot`, pick a display name and a username.
3. Copy the token (`7123456789:AAF...`) into `TELEGRAM_BOT_TOKEN`.

**Yandex Cloud**

1. Sign in at [cloud.yandex.com](https://cloud.yandex.com).
2. Create a folder and copy its ID → `YANDEX_FOLDER_ID`.
3. Create a service account with roles `ai.languageModels.user` and `ai.vision.user`.
4. Issue an API key for that service account → `YANDEX_API_KEY`.
5. The secret part is shown once. Save it immediately.

</details>

<a id="environment-variables"></a>

### Environment variables

| Variable | Required | Default | Description |
|---|:---:|---|---|
| `TELEGRAM_BOT_TOKEN` | ✅ | — | Token from @BotFather. |
| `YANDEX_FOLDER_ID` | ✅ | — | Yandex Cloud folder ID. |
| `YANDEX_API_KEY` | ✅ | — | API key of a service account with LLM + OCR roles. |
| `YANDEX_MODEL` | — | `yandexgpt-lite` | Model name. |
| `YANDEX_MODEL_VERSION` | — | `latest` | Model version. |
| `MAX_TOKENS` | — | `2000` | Maximum response length. |
| `TEMPERATURE` | — | `0.4` | Lower = more conservative phrasing. |

`.env` is git-ignored. No secrets ship with the repo.

<a id="usage"></a>

### Usage

```bash
python main.py
```

Then open the bot in Telegram and try:

| Command | What it does |
|---|---|
| `/start` | Short greeting and how to use the bot. |
| `/help` | What you can send (text, screenshots). |
| `/about` | The idea behind the bot. |
| *plain text* | Describe what you did — get three formulations back. |
| *photo* | OCR runs first, then the same flow. |

**Docker**

```bash
docker build -t antiobescenivatel .
docker run --env-file .env antiobescenivatel
```

For a long-running deployment, prefer `systemd` / `tmux` / a managed container host over `nohup`.

<a id="testing"></a>

### Testing

```bash
pytest
```

The suite covers:

- prompt assembly (system prompt format, OCR-source annotation, whitespace handling);
- LLM client (request shape, model URI, message roles, OCR pass-through);
- OCR client (full-text path, block-merging path, empty-response path, wrapped-response path).

All network calls are mocked — no real Yandex Cloud usage during tests.

<a id="roadmap"></a>

### Roadmap

The MVP is intentionally one feature. The structure (`core/`, `services/`, `bot/`) is set up so the rest of a personal assistant can plug into the same shell.

- [x] Text input → three-block formulation
- [x] Screenshot input via Yandex Vision OCR
- [ ] Conversation history per user (lightweight context)
- [ ] Style variants: ATS-style resume, LinkedIn About, brag document
- [ ] Tasks and reminders module
- [ ] Notes and "achievements log"
- [ ] Lightweight finance and planning modules
- [ ] Pluggable LLM backends (OpenAI-compatible adapter)

<a id="privacy-notes"></a>

### Privacy notes

- The bot has no database. Messages are processed in memory and not persisted by the bot itself.
- Telegram, Yandex Cloud, and your hosting provider have their own logging and retention policies — review them before sending anything sensitive.
- OCR requests set `x-data-logging-enabled: false` to opt out of request logging where supported.
- `.env` is git-ignored; do not commit tokens.

<a id="contributing"></a>

### Contributing

This is a small personal project, but ideas, bug reports and PRs are welcome.

1. Open an issue describing the change or the problem.
2. Fork, branch, commit in small steps.
3. Run `pytest` before opening a PR.
4. Keep the tone of the bot in mind: calm, accurate, no hype.

<a id="license"></a>

### License

License: **TBD**. MIT is the likely choice — confirmation will appear once a `LICENSE` file is added to the repository. Until then, treat the code as "all rights reserved" by default.

---

<a id="russian"></a>

## Русская версия

<sub><b>Навигация</b> · <a href="#что-делает-бот">Что делает</a> · <a href="#зачем-он-нужен">Зачем</a> · <a href="#пример">Пример</a> · <a href="#скриншоты">Скриншоты</a> · <a href="#возможности">Возможности</a> · <a href="#архитектура">Архитектура</a> · <a href="#стек">Стек</a> · <a href="#установка">Установка</a> · <a href="#переменные-окружения">Переменные окружения</a> · <a href="#использование">Использование</a> · <a href="#тесты">Тесты</a> · <a href="#планы">Планы</a> · <a href="#приватность">Приватность</a> · <a href="#участие">Участие</a> · <a href="#лицензия">Лицензия</a></sub>

<a id="что-делает-бот"></a>

### Что делает бот

Ты присылаешь короткий текст или скриншот своей работы — пуш, UX-строку, продуктовый текст, заметку о задаче. Бот извлекает смысл, смотрит, что именно ты сделала, и возвращает три спокойных формулировки:

- **Для портфолио** — несколько предложений в профессиональном контексте.
- **Для резюме** — одна-две строки в стиле bullet point, начинаются с глагола действия.
- **Чтобы не обесценивать** — короткое, человеческое объяснение, в чём ценность этой работы для пользователя, продукта или бизнеса.

Бот не выдумывает компании, метрики, даты или результаты. Если данных мало — формулирует аккуратно и говорит об этом прямо.

<a id="зачем-он-нужен"></a>

### Зачем он нужен

Многие сильные специалисты описывают свою работу так, будто это ничего. *«Просто написала пуш». «Я просто редактор». «Это ерунда»*. Этот язык цепляется — он попадает в резюме, портфолио, разговоры о зарплате и в самоощущение.

Бот сделан для редакторов, UX-writers, продуктовых райтеров, content-дизайнеров, маркетологов, продактов и всех, чью работу легко сделать невидимой. Это противоположность инфоцыганскому пафосу: без «революции», без «синергии», без «ты богиня». Просто спокойный взгляд со стороны, который помогает назвать вклад взрослыми словами.

<a id="пример"></a>

### Пример

> **Вход**
>
> *«ну я просто написала пуш для приложения»*

<table>
<tr>
<th align="left">📁 Для портфолио</th>
<td>Разработала короткую пользовательскую коммуникацию для мобильного продукта с учётом контекста, ограничений формата и цели взаимодействия.</td>
</tr>
<tr>
<th align="left">📄 Для резюме</th>
<td>Создавала продуктовые коммуникации для сценариев вовлечения пользователей в мобильном приложении.</td>
</tr>
<tr>
<th align="left">💬 Чтобы не обесценивать</th>
<td>Это не «просто пуш». Это маленькое продуктовое решение: что сказать, в какой момент, каким тоном и какую пользу это должно принести пользователю.</td>
</tr>
</table>

<a id="скриншоты"></a>

### Скриншоты

<table>
<tr>
<td align="center"><b>Английский сценарий</b></td>
<td align="center"><b>Русский сценарий</b></td>
</tr>
<tr>
<td><img src="assets/screenshots/chat-example-en.svg" alt="Chat example (EN)" width="100%"/></td>
<td><img src="assets/screenshots/chat-example-ru.svg" alt="Пример чата (RU)" width="100%"/></td>
</tr>
</table>

> Сейчас это аккуратные mockup-плейсхолдеры в формате реального ответа бота. По мере стабилизации MVP они будут заменены настоящими скриншотами с устройства.

<a id="возможности"></a>

### Возможности

- **Текст и скриншоты** — принимает и сообщения, и фотографии.
- **OCR для изображений** — Yandex Vision извлекает текст со скриншота до того, как его увидит LLM.
- **Три блока на выходе** — портфолио / резюме / «чтобы не обесценивать», в фиксированном формате.
- **Без выдумок** — в системном промпте прямо запрещено придумывать метрики, компании и результаты.
- **Откалиброванный тон** — без токсичной позитивности, без пафоса, без «ты невероятная».
- **Заменяемые клиенты** — `LLMClient` и `OCRClient` абстрактны; YandexGPT и Yandex Vision — реализации по умолчанию, замена — это правка одного класса.
- **Полностью асинхронно** — `aiogram 3.x` + `httpx.AsyncClient`.

<a id="архитектура"></a>

### Архитектура

Маленькое, аккуратное разделение. Слой бота умеет только говорить с Telegram; смысл живёт в `core/` и `services/`.

```
┌────────────────────┐   текст / фото    ┌──────────────────┐
│  Telegram-клиент   │ ────────────────▶ │   bot/handlers   │
└────────────────────┘                   └─────────┬────────┘
                                                   │
                       ┌───────────────────────────┼─────────────────────────┐
                       │                           │                         │
                       ▼                           ▼                         ▼
              ┌────────────────┐          ┌──────────────────┐       ┌──────────────────┐
              │  services/ocr  │          │  core/prompts    │       │  services/llm    │
              │  Yandex Vision │ ───────▶ │  system + user   │ ────▶ │  YandexGPT       │
              └────────────────┘          └──────────────────┘       └──────────────────┘
```

<details>
<summary><b>Структура проекта</b></summary>

```
.
├── bot/
│   └── handlers.py        # Маршруты Telegram: /start, /help, /about, текст, фото
├── core/
│   ├── config.py          # Типизированный конфиг из .env
│   └── prompts.py         # Системный промпт и сборка user-сообщения
├── services/
│   ├── llm_client.py      # LLMClient (абстракция) + YandexGPTClient
│   └── ocr_client.py      # OCRClient (абстракция) + YandexVisionOCR
├── tests/                 # pytest + pytest-asyncio, всё на моках
├── main.py                # Точка входа: конфиг → клиенты → диспетчер
├── requirements.txt
├── pytest.ini
├── Dockerfile
└── .env.example
```

</details>

<a id="стек"></a>

### Стек

| Слой | Выбор | Почему |
|---|---|---|
| Фреймворк бота | `aiogram` 3.x | Современный, async-нативный, чистый роутинг. |
| HTTP-клиент | `httpx` | Один async-клиент и для LLM, и для OCR. |
| LLM | YandexGPT (Foundation Models) | Качество на русском, доступность в регионе. |
| OCR | Yandex Vision OCR | Та же авторизация, что у LLM; много языков. |
| Конфиг | `python-dotenv` + `dataclass` | Типизированно, явно, падает на отсутствующих ключах. |
| Тесты | `pytest` + `pytest-asyncio` | Async-aware, на моках — без реальных запросов. |
| Контейнер | `python:3.12-slim` | Маленький, предсказуемый. |

<a id="установка"></a>

### Установка

**Требования:** Python 3.11+, токен Telegram-бота, аккаунт Yandex Cloud.

```bash
# 1. Клонировать
git clone https://github.com/DashaGoulyaeva/antiobescenivatel.git
cd antiobescenivatel

# 2. Виртуальное окружение
python -m venv .venv
source .venv/bin/activate           # Windows: .venv\Scripts\activate

# 3. Зависимости
pip install -r requirements.txt

# 4. Конфигурация
cp .env.example .env
# затем открой .env и впиши свои токены
```

<details>
<summary><b>Как получить токены</b></summary>

**Токен Telegram**

1. Открой [@BotFather](https://t.me/BotFather).
2. Отправь `/newbot`, задай имя и username.
3. Скопируй токен вида `7123456789:AAF...` в `TELEGRAM_BOT_TOKEN`.

**Yandex Cloud**

1. Зарегистрируйся на [cloud.yandex.ru](https://cloud.yandex.ru).
2. Создай каталог, скопируй его ID → `YANDEX_FOLDER_ID`.
3. В IAM создай сервисный аккаунт с ролями `ai.languageModels.user` и `ai.vision.user`.
4. Создай API-ключ для этого аккаунта → `YANDEX_API_KEY`.
5. Секретная часть показывается один раз — сохрани сразу.

</details>

<a id="переменные-окружения"></a>

### Переменные окружения

| Переменная | Обязательная | По умолчанию | Описание |
|---|:---:|---|---|
| `TELEGRAM_BOT_TOKEN` | ✅ | — | Токен от @BotFather. |
| `YANDEX_FOLDER_ID` | ✅ | — | ID каталога Yandex Cloud. |
| `YANDEX_API_KEY` | ✅ | — | API-ключ сервисного аккаунта с ролями LLM и OCR. |
| `YANDEX_MODEL` | — | `yandexgpt-lite` | Имя модели. |
| `YANDEX_MODEL_VERSION` | — | `latest` | Версия модели. |
| `MAX_TOKENS` | — | `2000` | Максимальная длина ответа. |
| `TEMPERATURE` | — | `0.4` | Меньше — формулировки осторожнее. |

`.env` в `.gitignore`. Секреты в репозиторий не попадают.

<a id="использование"></a>

### Использование

```bash
python main.py
```

Открой бота в Telegram и попробуй:

| Команда | Что делает |
|---|---|
| `/start` | Короткое приветствие и как пользоваться. |
| `/help` | Что можно прислать (текст, скриншот). |
| `/about` | Идея антиобесценивателя. |
| *обычный текст* | Опиши, что делала — получишь три формулировки. |
| *фото* | Сначала OCR, дальше тот же сценарий. |

**Docker**

```bash
docker build -t antiobescenivatel .
docker run --env-file .env antiobescenivatel
```

Для постоянной работы лучше `systemd` / `tmux` / managed-хостинг, а не `nohup`.

<a id="тесты"></a>

### Тесты

```bash
pytest
```

Покрыто:

- сборка промптов (формат системного промпта, OCR-аннотация, обработка пробелов);
- LLM-клиент (форма запроса, model URI, роли сообщений, проброс OCR-источника);
- OCR-клиент (full-text путь, склейка из блоков, пустой ответ, ответ в обёртке `result`).

Сетевые вызовы замоканы — реальный Yandex Cloud при тестах не дёргается.

<a id="планы"></a>

### Планы

MVP сознательно сфокусирован на одной функции. Структура (`core/`, `services/`, `bot/`) собрана так, чтобы остальной персональный ассистент мог подключиться в ту же оболочку.

- [x] Текст → три формулировки
- [x] Скриншот через Yandex Vision OCR
- [ ] История диалога по пользователю (лёгкий контекст)
- [ ] Варианты стилей: ATS-резюме, LinkedIn About, brag document
- [ ] Модуль задач и напоминаний
- [ ] Заметки и «журнал достижений»
- [ ] Лёгкие модули финансов и планирования
- [ ] Подключаемые LLM-провайдеры (OpenAI-совместимый адаптер)

<a id="приватность"></a>

### Приватность

- У бота нет базы данных. Сообщения обрабатываются в памяти и самим ботом не сохраняются.
- У Telegram, Yandex Cloud и хостинга — свои политики логов и хранения. Если шлёшь чувствительное — посмотри их заранее.
- В OCR-запросе ставится `x-data-logging-enabled: false`, чтобы отказаться от логирования там, где это поддерживается.
- `.env` в `.gitignore`; токены в репозиторий не коммитим.

<a id="участие"></a>

### Участие

Это маленький личный проект, но идеям, баг-репортам и PR-ам рада.

1. Открой issue с описанием изменения или проблемы.
2. Форкни, заведи ветку, маленькие коммиты.
3. Перед PR прогони `pytest`.
4. Сохраняй тон бота: спокойно, точно, без пафоса.

<a id="лицензия"></a>

### Лицензия

Лицензия: **TBD**. Скорее всего это будет MIT — это станет окончательным, когда в репозитории появится файл `LICENSE`. До этого момента код считается «all rights reserved» по умолчанию.

---

<div align="center">
<sub>Made with care for people whose work is easy to make invisible. · Сделано с заботой о тех, чью работу легко сделать невидимой.</sub>
</div>
