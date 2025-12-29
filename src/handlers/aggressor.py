"""Обработчики для тех, кто хочет измениться."""

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes, CallbackQueryHandler

from src.content.contacts import AGGRESSOR_RESOURCES
from src.content.articles import ARTICLE_FOR_AGGRESSORS
from src.utils.keyboards import (
    get_aggressor_frequency_keyboard,
    get_aggressor_alcohol_keyboard,
    get_back_to_menu_keyboard,
)

AGGRESSOR_INTRO = """
💪 *Хочу измениться*

То, что вы здесь — важный первый шаг.
Многие никогда не доходят до признания проблемы.

Насилие — это выбор. И выбор измениться — тоже возможен.
Но это потребует серьёзной работы.

Несколько вопросов, чтобы понять ситуацию:

*Это случилось впервые или было раньше?*
"""

FREQUENCY_RESPONSE = {
    "first": """
Хорошо, что вы сразу обратили внимание.

Первый раз — это момент когда ещё можно всё изменить, не допустив повторения.
""",
    "rare": """
Даже редкие случаи — это паттерн, который может усугубляться.

Важно разобраться с причинами сейчас.
""",
    "regular": """
Регулярность говорит о сформированном паттерне.

Это сложнее изменить самостоятельно, но возможно с помощью профессионалов.
""",
}

ALCOHOL_QUESTION = """
*Употребляли ли вы алкоголь или наркотики когда это произошло?*
"""

FINAL_RESPONSE_WITH_ALCOHOL = """
📋 *Ваша ситуация*

{frequency_text}

Вы указали что был алкоголь/наркотики.

*Важно понять:*
• Алкоголь не оправдание, но может быть триггером
• Часто агрессия и зависимость связаны
• Нужно работать с обеими проблемами

*Ваши следующие шаги:*

1. 🧠 *Терапия работы с гневом*
   Найти психотерапевта

2. 🍷 *Работа с зависимостью*
   Анонимные Алкоголики: aa.org.ru
   Линия помощи: 8-800-222-00-01

3. 📞 *Телефон доверия*
   8-800-2000-122 (бесплатно)

*Вы не плохой человек.* Но ваше поведение причиняет боль — и это можно изменить.

_Готовы ли вы сделать эти шаги?_
"""

FINAL_RESPONSE_NO_ALCOHOL = """
📋 *Ваша ситуация*

{frequency_text}

*Важно понять:*
• Насилие — выученное поведение
• За агрессией часто стоит своя боль
• Изменения возможны, но нужна работа

*Ваши следующие шаги:*

1. 🧠 *Терапия работы с гневом*
   Найти психотерапевта

2. 👥 *Группы поддержки*
   Для мужчин с проблемой агрессии

3. 📞 *Телефон доверия*
   8-800-2000-122 (бесплатно)

*Вы не плохой человек.* Но ваше поведение причиняет боль — и это можно изменить.

_Готовы ли вы сделать эти шаги?_
"""


def get_aggressor_final_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура после финального ответа."""
    keyboard = [
        [
            InlineKeyboardButton(
                "📖 Подробнее о пути изменений", callback_data="article_for_aggressors"
            )
        ],
        [InlineKeyboardButton("📞 Ресурсы и контакты", callback_data="aggressor_resources")],
        [InlineKeyboardButton("🏠 Главное меню", callback_data="main_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)


async def aggressor_menu_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Начало flow для агрессоров."""
    query = update.callback_query
    if query:
        await query.answer()
        context.user_data["aggressor_flow"] = {}
        await query.edit_message_text(
            AGGRESSOR_INTRO,
            parse_mode="Markdown",
            reply_markup=get_aggressor_frequency_keyboard(),
        )


async def aggressor_situation_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Начало flow из выбора ситуации."""
    query = update.callback_query
    if query:
        await query.answer()
        context.user_data["aggressor_flow"] = {}
        await query.edit_message_text(
            AGGRESSOR_INTRO,
            parse_mode="Markdown",
            reply_markup=get_aggressor_frequency_keyboard(),
        )


async def aggressor_frequency_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Обработка ответа о частоте."""
    query = update.callback_query
    if not query or not query.data:
        return

    await query.answer()

    frequency = query.data.replace("aggressor_", "")
    context.user_data.setdefault("aggressor_flow", {})["frequency"] = frequency

    await query.edit_message_text(
        ALCOHOL_QUESTION,
        parse_mode="Markdown",
        reply_markup=get_aggressor_alcohol_keyboard(),
    )


async def aggressor_alcohol_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Обработка ответа об алкоголе и показ финального ответа."""
    query = update.callback_query
    if not query or not query.data:
        return

    await query.answer()

    alcohol = "yes" in query.data
    flow_data = context.user_data.get("aggressor_flow", {})
    frequency = flow_data.get("frequency", "first")

    frequency_text = FREQUENCY_RESPONSE.get(frequency, FREQUENCY_RESPONSE["first"])

    if alcohol:
        response = FINAL_RESPONSE_WITH_ALCOHOL.format(frequency_text=frequency_text)
    else:
        response = FINAL_RESPONSE_NO_ALCOHOL.format(frequency_text=frequency_text)

    await query.edit_message_text(
        response,
        parse_mode="Markdown",
        reply_markup=get_aggressor_final_keyboard(),
    )


async def aggressor_resources_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Ресурсы для агрессоров."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            AGGRESSOR_RESOURCES,
            parse_mode="Markdown",
            reply_markup=get_back_to_menu_keyboard(),
        )


async def article_for_aggressors_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Статья для агрессоров."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            ARTICLE_FOR_AGGRESSORS,
            parse_mode="Markdown",
            reply_markup=get_back_to_menu_keyboard(),
        )


def get_aggressor_handlers() -> list:
    """Возвращает обработчики для агрессоров."""
    return [
        CallbackQueryHandler(aggressor_menu_handler, pattern="^menu_aggressor$"),
        CallbackQueryHandler(aggressor_situation_handler, pattern="^situation_aggressor$"),
        CallbackQueryHandler(
            aggressor_frequency_handler, pattern="^aggressor_(first|rare|regular)$"
        ),
        CallbackQueryHandler(
            aggressor_alcohol_handler, pattern="^aggressor_alcohol_(yes|no)$"
        ),
        CallbackQueryHandler(aggressor_resources_handler, pattern="^aggressor_resources$"),
        CallbackQueryHandler(
            article_for_aggressors_handler, pattern="^article_for_aggressors$"
        ),
    ]
