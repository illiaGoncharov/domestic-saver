"""Обработчики оценки ситуации ('Это насилие?')."""

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes, CallbackQueryHandler

from src.utils.keyboards import get_back_to_menu_keyboard

ASSESSMENT_INTRO = """
❓ *Хочу понять свою ситуацию*

Многие сомневаются. Это нормально — особенно если вам говорят что "ничего страшного" или "сама/сам виноват(а)".

Давайте разберёмся. Я задам несколько вопросов.

*Важно:* это не диагноз, а инструмент для размышления.
"""

ASSESSMENT_QUESTIONS = [
    ("q1", "Партнёр контролирует с кем вы общаетесь?"),
    ("q2", "Кричит, оскорбляет, унижает?"),
    ("q3", "Угрожает (причинить вред вам, детям, себе)?"),
    ("q4", "Бьёт, толкает, удерживает силой?"),
    ("q5", "Контролирует ваши деньги?"),
    ("q6", "Говорит что без него/неё вы никто?"),
    ("q7", "После скандала делает подарки, обещает измениться?"),
    ("q8", "Вы боитесь его/её реакции?"),
    ("q9", "Ходите 'на цыпочках', чтобы не злить?"),
    ("q10", "Чувствуете что ваши чувства обесценивают ('тебе показалось')?"),
]


def get_question_keyboard(question_id: str) -> InlineKeyboardMarkup:
    """Клавиатура для вопроса оценки."""
    keyboard = [
        [
            InlineKeyboardButton("Да", callback_data=f"assess_{question_id}_yes"),
            InlineKeyboardButton("Нет", callback_data=f"assess_{question_id}_no"),
        ],
        [InlineKeyboardButton("Пропустить", callback_data=f"assess_{question_id}_skip")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_result_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура после результатов."""
    keyboard = [
        [InlineKeyboardButton("📚 Узнать о видах насилия", callback_data="article_types")],
        [
            InlineKeyboardButton(
                "🧠 Психологическое насилие", callback_data="article_psychological"
            )
        ],
        [InlineKeyboardButton("📋 План безопасности", callback_data="article_safety_plan")],
        [InlineKeyboardButton("📞 Контакты помощи", callback_data="menu_contacts")],
        [InlineKeyboardButton("🏠 Главное меню", callback_data="main_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)


async def assessment_menu_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Начало оценки ситуации."""
    query = update.callback_query
    if query:
        await query.answer()

        context.user_data["assessment_answers"] = {}
        context.user_data["assessment_index"] = 0

        keyboard = [
            [InlineKeyboardButton("📋 Начать", callback_data="assessment_start")],
            [InlineKeyboardButton("🏠 Главное меню", callback_data="main_menu")],
        ]

        await query.edit_message_text(
            ASSESSMENT_INTRO,
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard),
        )


async def assessment_situation_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Начало оценки из выбора ситуации."""
    query = update.callback_query
    if query:
        await query.answer()

        context.user_data["assessment_answers"] = {}
        context.user_data["assessment_index"] = 0

        keyboard = [
            [InlineKeyboardButton("📋 Начать", callback_data="assessment_start")],
            [InlineKeyboardButton("🏠 Главное меню", callback_data="main_menu")],
        ]

        await query.edit_message_text(
            ASSESSMENT_INTRO,
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard),
        )


async def assessment_start_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Начало вопросов."""
    query = update.callback_query
    if query:
        await query.answer()

        context.user_data["assessment_answers"] = {}
        context.user_data["assessment_index"] = 0

        question_id, question_text = ASSESSMENT_QUESTIONS[0]

        await query.edit_message_text(
            f"*Вопрос 1 из {len(ASSESSMENT_QUESTIONS)}*\n\n{question_text}",
            parse_mode="Markdown",
            reply_markup=get_question_keyboard(question_id),
        )


async def assessment_answer_handler(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Обработка ответа на вопрос."""
    query = update.callback_query
    if not query or not query.data:
        return

    await query.answer()

    parts = query.data.split("_")
    if len(parts) < 3:
        return

    question_id = parts[1]
    answer = parts[2]

    answers = context.user_data.get("assessment_answers", {})
    if answer == "yes":
        answers[question_id] = True
    elif answer == "no":
        answers[question_id] = False
    context.user_data["assessment_answers"] = answers

    current_index = context.user_data.get("assessment_index", 0) + 1
    context.user_data["assessment_index"] = current_index

    if current_index >= len(ASSESSMENT_QUESTIONS):
        await show_assessment_results(query, context)
    else:
        question_id, question_text = ASSESSMENT_QUESTIONS[current_index]
        await query.edit_message_text(
            f"*Вопрос {current_index + 1} из {len(ASSESSMENT_QUESTIONS)}*\n\n{question_text}",
            parse_mode="Markdown",
            reply_markup=get_question_keyboard(question_id),
        )


async def show_assessment_results(query, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Показать результаты оценки."""
    answers = context.user_data.get("assessment_answers", {})
    yes_count = sum(1 for v in answers.values() if v is True)

    if yes_count == 0:
        result_text = """
✅ *Результат*

Вы не отметили ни одного пункта.

Это хороший знак, но если вы всё равно чувствуете что что-то не так — доверяйте своим ощущениям.

Иногда насилие бывает неочевидным.

Если хотите узнать больше — изучите базу знаний.
"""
    elif yes_count <= 3:
        result_text = f"""
🟡 *Результат*

Вы отметили {yes_count} пункт(а/ов).

Это может указывать на нездоровую динамику в отношениях.

*Что это значит:*
Не обязательно "насилие", но признаки токсичности.

*Что делать:*
• Обратите внимание на паттерны
• Поговорите с терапевтом
• Изучите информацию о здоровых отношениях

Ваши чувства важны.
"""
    else:
        result_text = f"""
🔴 *Результат*

Вы отметили {yes_count} пунктов.

Это серьёзные признаки нездоровых или абьюзивных отношений.

*Важно понять:*
• Это НЕ ваша вина
• Вы НЕ преувеличиваете
• Ваши чувства важны

*Что делать:*
• Изучите информацию о насилии
• Составьте план безопасности
• Обратитесь за помощью когда будете готовы

📞 Телефон доверия: 8-800-2000-122

_Вы заслуживаете безопасных отношений._
"""

    await query.edit_message_text(
        result_text,
        parse_mode="Markdown",
        reply_markup=get_result_keyboard(),
    )


def get_assessment_handlers() -> list:
    """Возвращает обработчики оценки ситуации."""
    return [
        CallbackQueryHandler(assessment_menu_handler, pattern="^menu_assessment$"),
        CallbackQueryHandler(assessment_situation_handler, pattern="^situation_assessment$"),
        CallbackQueryHandler(assessment_start_handler, pattern="^assessment_start$"),
        CallbackQueryHandler(assessment_answer_handler, pattern="^assess_q\\d+_(yes|no|skip)$"),
    ]
