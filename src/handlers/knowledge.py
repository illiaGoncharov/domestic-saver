"""Обработчики базы знаний."""

from telegram import Update
from telegram.ext import ContextTypes, CallbackQueryHandler

from src.content.articles import ARTICLES_INDEX
from src.utils.keyboards import (
    get_knowledge_menu_keyboard,
    get_back_to_knowledge_keyboard,
)


async def knowledge_menu_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Меню базы знаний."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            "📚 *База знаний*\n\n"
            "Выберите тему:",
            parse_mode="Markdown",
            reply_markup=get_knowledge_menu_keyboard(),
        )


async def article_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Показ статьи из базы знаний."""
    query = update.callback_query
    if not query or not query.data:
        return

    await query.answer()

    article_key = query.data.replace("article_", "")

    article_text = ARTICLES_INDEX.get(article_key)

    if article_text:
        await query.edit_message_text(
            article_text,
            parse_mode="Markdown",
            reply_markup=get_back_to_knowledge_keyboard(),
        )
    else:
        await query.edit_message_text(
            "Статья не найдена.",
            parse_mode="Markdown",
            reply_markup=get_back_to_knowledge_keyboard(),
        )


def get_knowledge_handlers() -> list:
    """Возвращает обработчики базы знаний."""
    return [
        CallbackQueryHandler(knowledge_menu_handler, pattern="^menu_knowledge$"),
        CallbackQueryHandler(article_handler, pattern="^article_"),
    ]
