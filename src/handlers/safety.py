"""Обработчики функций безопасности (кнопка паники и т.д.)."""

from telegram import Update
from telegram.ext import (
    ContextTypes,
    MessageHandler,
    CallbackQueryHandler,
    filters,
)

from src.config import PANIC_KEYWORDS
from src.content.messages import PANIC_RECIPE, BACK_TO_SAFETY
from src.utils.keyboards import get_back_to_menu_keyboard, get_safety_options_keyboard

SAFETY_TIPS = """
🔒 *Как пользоваться ботом безопасно*

*Если партнёр может увидеть телефон:*

• Напишите "рецепт" — бот покажет рецепт борща
• Очистите историю чата после использования
• Используйте бота когда партнёра нет рядом

*Как очистить историю:*
1. Откройте чат с ботом
2. Нажмите на имя бота вверху
3. Выберите "Очистить историю" или "Удалить чат"

*Приватный режим Telegram:*
• Установите код-пароль на Telegram
• Включите двухфакторную аутентификацию

_Ваша безопасность — приоритет._
"""

DIGITAL_SAFETY = """
📱 *Цифровая безопасность*

*Если партнёр следит за вашим телефоном:*

☐ Проверьте установленные приложения
☐ Смените пароли (с безопасного устройства)
☐ Проверьте общий доступ к геолокации
☐ Проверьте связанные аккаунты

*Безопасная связь:*
• Используйте телефон друга/работы
• Публичный компьютер (библиотека)
• Очищайте историю браузера

*Соцсети:*
• Проверьте настройки приватности
• Кто видит ваши публикации
• Геометки на фото

*Если планируете уйти:*
• Не ищите жильё/юристов с общего устройства
• Заведите отдельный email
• Сохраните важные контакты в надёжном месте

_При необходимости обратитесь к специалисту по безопасности._
"""


async def panic_button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик кнопки паники — показывает рецепт борща."""
    if update.message:
        await update.message.reply_text(
            PANIC_RECIPE,
            parse_mode="Markdown",
        )


async def safety_menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Меню безопасности."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            "⚙️ *Настройки безопасности*\n\n"
            "Выберите раздел:",
            parse_mode="Markdown",
            reply_markup=get_safety_options_keyboard(),
        )


async def safety_tips_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Советы по безопасности."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            SAFETY_TIPS,
            parse_mode="Markdown",
            reply_markup=get_back_to_menu_keyboard(),
        )


async def digital_safety_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Цифровая безопасность."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            DIGITAL_SAFETY,
            parse_mode="Markdown",
            reply_markup=get_back_to_menu_keyboard(),
        )


def create_panic_filter() -> filters.BaseFilter:
    """Создаёт фильтр для ключевых слов паники."""
    panic_regex = "|".join(PANIC_KEYWORDS)
    return filters.Regex(f"(?i)^({panic_regex})$")


def get_safety_handlers() -> list:
    """Возвращает обработчики безопасности."""
    return [
        MessageHandler(create_panic_filter(), panic_button_handler),
        CallbackQueryHandler(safety_menu_handler, pattern="^menu_safety$"),
        CallbackQueryHandler(safety_tips_handler, pattern="^safety_tips$"),
        CallbackQueryHandler(digital_safety_handler, pattern="^safety_digital$"),
    ]
