"""Конфигурация бота."""

import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")

if not TELEGRAM_BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN не установлен в переменных окружения")

BOT_NAME = "Маяк"

PANIC_KEYWORDS = ["рецепт", "recipe", "борщ"]
