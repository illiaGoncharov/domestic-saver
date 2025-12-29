"""Обработчики онбординга и главного меню."""

from telegram import Update
from telegram.ext import (
    ContextTypes,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
)

from src.content.messages import (
    WELCOME_MESSAGE,
    AFTER_GENDER_SELECTION,
    MAIN_MENU_TEXT,
    SAFETY_REMINDER,
)
from src.utils.keyboards import (
    get_gender_keyboard,
    get_situation_keyboard,
    get_main_menu_keyboard,
)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /start."""
    if update.message:
        await update.message.reply_text(
            WELCOME_MESSAGE,
            parse_mode="Markdown",
            reply_markup=get_gender_keyboard(),
        )


async def gender_selection_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Обработчик выбора пола."""
    query = update.callback_query
    if not query:
        return

    await query.answer()

    gender = query.data.replace("gender_", "")
    context.user_data["gender"] = gender

    await query.edit_message_text(
        AFTER_GENDER_SELECTION,
        parse_mode="Markdown",
        reply_markup=get_situation_keyboard(),
    )


async def main_menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Показывает главное меню."""
    query = update.callback_query

    if query:
        await query.answer()
        await query.edit_message_text(
            MAIN_MENU_TEXT + "\n" + SAFETY_REMINDER,
            parse_mode="Markdown",
            reply_markup=get_main_menu_keyboard(),
        )
    elif update.message:
        await update.message.reply_text(
            MAIN_MENU_TEXT + "\n" + SAFETY_REMINDER,
            parse_mode="Markdown",
            reply_markup=get_main_menu_keyboard(),
        )


async def menu_text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик текстовой команды 'меню'."""
    if update.message:
        await update.message.reply_text(
            MAIN_MENU_TEXT + "\n" + SAFETY_REMINDER,
            parse_mode="Markdown",
            reply_markup=get_main_menu_keyboard(),
        )


def get_start_handlers() -> list:
    """Возвращает обработчики онбординга."""
    return [
        CommandHandler("start", start_command),
        CommandHandler("menu", main_menu_handler),
        CallbackQueryHandler(gender_selection_handler, pattern="^gender_"),
        CallbackQueryHandler(main_menu_handler, pattern="^main_menu$"),
        MessageHandler(filters.Regex("(?i)^меню$"), menu_text_handler),
    ]
