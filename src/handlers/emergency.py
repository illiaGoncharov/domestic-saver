"""Обработчики экстренных ситуаций."""

from telegram import Update
from telegram.ext import ContextTypes, CallbackQueryHandler

from src.content.contacts import EMERGENCY_CONTACTS, EMERGENCY_CONTACTS_SHORT
from src.content.articles import ARTICLE_SAFETY_PLAN
from src.utils.keyboards import (
    get_emergency_status_keyboard,
    get_emergency_safe_options_keyboard,
    get_back_to_menu_keyboard,
)

EMERGENCY_INTRO = """
🆘 *Экстренная помощь*

Вы в безопасности прямо сейчас?
"""

DANGER_RESPONSE = """
🔴 *Если вашей жизни угрожает опасность:*

📞 *Звоните 112 или 102*

Если не можете говорить — отправьте SMS на 112.

Если он/она может увидеть телефон, напишите "рецепт" — я покажу рецепт борща.

*Когда будете в безопасности — возвращайтесь.*

_Ваша безопасность важнее всего._
"""

RISK_RESPONSE = """
🟡 *Хорошо, что вы сейчас одни.*

У нас есть время подготовиться.

*Самое важное сейчас — план если он/она вернётся:*

• Есть ли куда уйти? (соседи, друзья, родители)
• Документы и ключи под рукой?
• Телефон заряжен?

{contacts}

*Хотите составить план безопасности?*
""".format(contacts=EMERGENCY_CONTACTS_SHORT)

SAFE_RESPONSE = """
🟢 *Хорошо, что вы в безопасности.*

Что для вас сейчас важнее?
"""

RIGHTS_INFO = """
⚖️ *Ваши права и опции*

*Если произошло насилие:*

1. *Зафиксировать травмы* — обратиться в травмпункт
   (справка понадобится для заявления)

2. *Заявление в полицию* — можно подать в любом отделении
   • Побои — ст. 116 УК РФ
   • Угрозы убийством — ст. 119 УК РФ
   • Истязание — ст. 117 УК РФ

3. *Охранный ордер* — можно получить через суд
   (запрет приближаться)

4. *Кризисный центр* — временное жильё и помощь

*Важно:*
Для конкретных шагов рекомендую консультацию юриста.

{contacts}
""".format(contacts=EMERGENCY_CONTACTS_SHORT)


async def emergency_menu_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Начало экстренного flow."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            EMERGENCY_INTRO,
            parse_mode="Markdown",
            reply_markup=get_emergency_status_keyboard(),
        )


async def emergency_situation_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Начало экстренного flow из выбора ситуации."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            EMERGENCY_INTRO,
            parse_mode="Markdown",
            reply_markup=get_emergency_status_keyboard(),
        )


async def emergency_danger_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Критическая ситуация — угроза жизни."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            DANGER_RESPONSE,
            parse_mode="Markdown",
            reply_markup=get_back_to_menu_keyboard(),
        )


async def emergency_risk_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Ситуация риска — партнёр может вернуться."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            RISK_RESPONSE,
            parse_mode="Markdown",
            reply_markup=get_emergency_safe_options_keyboard(),
        )


async def emergency_safe_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Пользователь в безопасности."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            SAFE_RESPONSE,
            parse_mode="Markdown",
            reply_markup=get_emergency_safe_options_keyboard(),
        )


async def safe_rights_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Информация о правах."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            RIGHTS_INFO,
            parse_mode="Markdown",
            reply_markup=get_back_to_menu_keyboard(),
        )


async def safe_contacts_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Контакты помощи."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            EMERGENCY_CONTACTS,
            parse_mode="Markdown",
            reply_markup=get_back_to_menu_keyboard(),
        )


async def safe_talk_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Поговорить о произошедшем."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            "💬 *Поговорить о том, что произошло*\n\n"
            "Я — бот, и не могу заменить живого человека.\n\n"
            "Но я могу направить вас к тем, кто выслушает:\n\n"
            "📞 *Телефон доверия:* 8-800-2000-122\n"
            "   _Бесплатно, анонимно, 24/7_\n\n"
            "📞 *АННА Центр:* 8-800-7000-600\n"
            "   _Специализируются на домашнем насилии_\n\n"
            "Там работают люди, которые понимают через что вы проходите.\n\n"
            "_Вы не одиноки._",
            parse_mode="Markdown",
            reply_markup=get_back_to_menu_keyboard(),
        )


async def safe_plan_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """План безопасности."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            ARTICLE_SAFETY_PLAN,
            parse_mode="Markdown",
            reply_markup=get_back_to_menu_keyboard(),
        )


async def contacts_menu_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Контакты из главного меню."""
    query = update.callback_query
    if query:
        await query.answer()
        await query.edit_message_text(
            EMERGENCY_CONTACTS,
            parse_mode="Markdown",
            reply_markup=get_back_to_menu_keyboard(),
        )


def get_emergency_handlers() -> list:
    """Возвращает обработчики экстренных ситуаций."""
    return [
        CallbackQueryHandler(emergency_menu_handler, pattern="^menu_emergency$"),
        CallbackQueryHandler(emergency_situation_handler, pattern="^situation_emergency$"),
        CallbackQueryHandler(emergency_danger_handler, pattern="^emergency_danger$"),
        CallbackQueryHandler(emergency_risk_handler, pattern="^emergency_risk$"),
        CallbackQueryHandler(emergency_safe_handler, pattern="^emergency_safe$"),
        CallbackQueryHandler(safe_rights_handler, pattern="^safe_rights$"),
        CallbackQueryHandler(safe_contacts_handler, pattern="^safe_contacts$"),
        CallbackQueryHandler(safe_talk_handler, pattern="^safe_talk$"),
        CallbackQueryHandler(safe_plan_handler, pattern="^safe_plan$"),
        CallbackQueryHandler(contacts_menu_handler, pattern="^menu_contacts$"),
    ]
