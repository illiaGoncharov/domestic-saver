"""Обработчики для родственников и близких."""

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes, CallbackQueryHandler

from src.content.articles import ARTICLE_FOR_RELATIVES
from src.content.contacts import EMERGENCY_CONTACTS_SHORT
from src.utils.keyboards import (
    get_relative_asked_keyboard,
    get_relative_danger_keyboard,
    get_back_to_menu_keyboard,
)

RELATIVES_INTRO = """
👨‍👩‍👧 *Хочу помочь близкому*

Понимаю вашу тревогу за близкого человека.

Несколько важных вопросов:

*Ваш близкий сам обращался к вам за помощью?*
"""

DANGER_QUESTION = """
*Есть ли угроза жизни или здоровью?*
"""

RESPONSE_ASKED_YES = """
✅ *Близкий просит помощи*

Это важно — значит, человек готов принимать поддержку.

*Что вы можете сделать:*

• 👂 *Выслушать без осуждения*
  Не перебивать, не давать советов сразу

• 💛 *Поверить*
  "Я тебе верю. Это не твоя вина."

• 📋 *Помочь с информацией*
  Дать контакты служб помощи

• 🏠 *Предложить конкретную помощь*
  "Ты можешь остановиться у меня"

*Чего НЕ делать:*
• Не давить "ты должен/должна уйти"
• Не вмешиваться напрямую
• Не угрожать "я сам/а ему/ей скажу"

{contacts}
""".format(contacts=EMERGENCY_CONTACTS_SHORT)

RESPONSE_NOT_ASKED_DANGER = """
🔴 *Есть угроза жизни*

Это серьёзная ситуация.

*Если есть непосредственная угроза:*
📞 Полиция: 102 / 112

*Если угроза не прямо сейчас:*

Важно действовать осторожно:
• Не вмешивайтесь напрямую — это может спровоцировать эскалацию
• Дайте знать что вы рядом (без давления)
• Подготовьте план помощи когда попросит

*Что можно сделать:*
• Сохранить контакты служб помощи
• Быть готовым принять если решит уйти
• Позвонить на горячую линию за консультацией

📞 АННА Центр: 8-800-7000-600
_Они консультируют и родственников_
"""

RESPONSE_NOT_ASKED_NO_DANGER = """
🟡 *Близкий не просит помощи*

Это сложная ситуация.

*Важно понять:*
• Если человек не готов — вы не сможете заставить
• Давление может оттолкнуть
• Вы не знаете всей ситуации изнутри

*Что вы МОЖЕТЕ:*
• Дать знать что вы рядом (без осуждения партнёра)
• Задавать открытые вопросы ("как ты?")
• Не обсуждать ситуацию с другими родственниками
• Быть готовым помочь когда попросит

*Чего НЕЛЬЗЯ:*
• Вмешиваться напрямую
• Ставить ультиматумы ("или он/она или мы")
• Обсуждать жизнь близкого за спиной
• Говорить "я бы никогда так не жил/а"

*Что сказать:*
✅ "Я рядом, если нужно поговорить"
✅ "Как ты себя чувствуешь?"
✅ "Я поддержу любое твоё решение"
"""

RESPONSE_SAYS_OK = """
🤔 *Близкий говорит что всё хорошо*

Это частая ситуация.

*Почему так бывает:*
• Стыд или страх
• Не готов признать проблему
• Надежда что изменится
• Защищает партнёра
• Действительно так думает

*Что делать:*
• Не настаивать — это оттолкнёт
• Просто быть рядом
• Не осуждать партнёра вслух
• Оставить "дверь открытой"

*Что можно сказать:*
"Я рад(а) что у тебя всё хорошо. 
Знай, что если что-то изменится — я рядом, без осуждения."

*Важно:*
Позаботьтесь и о себе. Наблюдать за близким в сложной ситуации — эмоционально тяжело.
"""

CRISIS_RESPONSE = """
💑 *Пара в кризисе*

Хорошо, что вы обратили внимание на проблему.

*Если в отношениях есть:*
• Крики, скандалы
• Отдаление
• Потеря доверия

*Но НЕТ:*
• Физического насилия
• Угроз
• Контроля

→ Это кризис коммуникации. Можно работать вместе.

*Рекомендации:*
🧠 *Парная терапия* — найдите семейного психолога
📚 *Ненасильственное общение* — изучите методики
🛠 *Правила "честной ссоры"* — договоритесь о границах

*Если ЕСТЬ признаки насилия:*
При насилии нельзя идти на парную терапию — это небезопасно.

Сначала нужна индивидуальная работа каждого.
"""


def get_relatives_next_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура после ответа."""
    keyboard = [
        [
            InlineKeyboardButton(
                "📖 Подробный гайд", callback_data="article_for_relatives"
            )
        ],
        [InlineKeyboardButton("📞 Контакты помощи", callback_data="menu_contacts")],
        [InlineKeyboardButton("🏠 Главное меню", callback_data="main_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)


async def relatives_menu_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Начало flow для родственников."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            RELATIVES_INTRO,
            parse_mode="Markdown",
            reply_markup=get_relative_asked_keyboard(),
        )


async def relatives_situation_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Начало flow из выбора ситуации."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            RELATIVES_INTRO,
            parse_mode="Markdown",
            reply_markup=get_relative_asked_keyboard(),
        )


async def relative_asked_yes_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Близкий просил о помощи."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            RESPONSE_ASKED_YES,
            parse_mode="Markdown",
            reply_markup=get_relatives_next_keyboard(),
        )


async def relative_asked_no_see_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Близкий не просил, но видно что плохо."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            DANGER_QUESTION,
            parse_mode="Markdown",
            reply_markup=get_relative_danger_keyboard(),
        )


async def relative_asked_no_ok_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Близкий говорит что всё хорошо."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            RESPONSE_SAYS_OK,
            parse_mode="Markdown",
            reply_markup=get_relatives_next_keyboard(),
        )


async def relative_danger_yes_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Есть угроза жизни."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            RESPONSE_NOT_ASKED_DANGER,
            parse_mode="Markdown",
            reply_markup=get_relatives_next_keyboard(),
        )


async def relative_danger_no_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Нет угрозы жизни."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            RESPONSE_NOT_ASKED_NO_DANGER,
            parse_mode="Markdown",
            reply_markup=get_relatives_next_keyboard(),
        )


async def relative_danger_unsure_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Не уверен насчёт угрозы."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            RESPONSE_NOT_ASKED_NO_DANGER,
            parse_mode="Markdown",
            reply_markup=get_relatives_next_keyboard(),
        )


async def crisis_situation_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Пара в кризисе."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            CRISIS_RESPONSE,
            parse_mode="Markdown",
            reply_markup=get_relatives_next_keyboard(),
        )


async def article_for_relatives_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Статья для родственников."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            ARTICLE_FOR_RELATIVES,
            parse_mode="Markdown",
            reply_markup=get_back_to_menu_keyboard(),
        )


def get_relatives_handlers() -> list:
    """Возвращает обработчики для родственников."""
    return [
        CallbackQueryHandler(relatives_menu_handler, pattern="^menu_relatives$"),
        CallbackQueryHandler(relatives_situation_handler, pattern="^situation_relative$"),
        CallbackQueryHandler(relative_asked_yes_handler, pattern="^relative_asked_yes$"),
        CallbackQueryHandler(relative_asked_no_see_handler, pattern="^relative_asked_no_see$"),
        CallbackQueryHandler(relative_asked_no_ok_handler, pattern="^relative_asked_no_ok$"),
        CallbackQueryHandler(relative_danger_yes_handler, pattern="^relative_danger_yes$"),
        CallbackQueryHandler(relative_danger_no_handler, pattern="^relative_danger_no$"),
        CallbackQueryHandler(relative_danger_unsure_handler, pattern="^relative_danger_unsure$"),
        CallbackQueryHandler(crisis_situation_handler, pattern="^situation_crisis$"),
        CallbackQueryHandler(
            article_for_relatives_handler, pattern="^article_for_relatives$"
        ),
    ]
