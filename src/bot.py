"""Главный модуль Telegram-бота Маяк."""

import logging

from telegram import Update
from telegram.ext import (
    Application,
    ContextTypes,
    MessageHandler,
    filters,
)

from src.config import TELEGRAM_BOT_TOKEN
from src.content.messages import NOT_UNDERSTOOD
from src.utils.keyboards import get_main_menu_keyboard
from src.handlers import (
    get_start_handlers,
    get_emergency_handlers,
    get_assessment_handlers,
    get_aggressor_handlers,
    get_relatives_handlers,
    get_knowledge_handlers,
    get_safety_handlers,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logging.getLogger("httpx").setLevel(logging.WARNING)

logger = logging.getLogger(__name__)


async def fallback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик неизвестных сообщений."""
    if update.message:
        await update.message.reply_text(
            NOT_UNDERSTOOD,
            parse_mode="Markdown",
            reply_markup=get_main_menu_keyboard(),
        )


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик ошибок."""
    logger.error("Exception while handling an update:", exc_info=context.error)


def main() -> None:
    """Запуск бота."""
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    for handler in get_safety_handlers():
        application.add_handler(handler)

    for handler in get_start_handlers():
        application.add_handler(handler)

    for handler in get_emergency_handlers():
        application.add_handler(handler)

    for handler in get_assessment_handlers():
        application.add_handler(handler)

    for handler in get_aggressor_handlers():
        application.add_handler(handler)

    for handler in get_relatives_handlers():
        application.add_handler(handler)

    for handler in get_knowledge_handlers():
        application.add_handler(handler)

    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, fallback_handler)
    )

    application.add_error_handler(error_handler)

    logger.info("Бот запущен. Нажмите Ctrl+C для остановки.")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
