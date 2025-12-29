"""Клавиатуры бота."""

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup


def get_gender_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура выбора пола."""
    keyboard = [
        [InlineKeyboardButton("👨 Мужчина", callback_data="gender_male")],
        [InlineKeyboardButton("👩 Женщина", callback_data="gender_female")],
        [InlineKeyboardButton("🙂 Не хочу указывать", callback_data="gender_other")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_situation_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура выбора ситуации."""
    keyboard = [
        [
            InlineKeyboardButton(
                "🆘 Экстренная ситуация", callback_data="situation_emergency"
            )
        ],
        [
            InlineKeyboardButton(
                "❓ Хочу понять свою ситуацию", callback_data="situation_assessment"
            )
        ],
        [
            InlineKeyboardButton(
                "💪 Хочу измениться", callback_data="situation_aggressor"
            )
        ],
        [
            InlineKeyboardButton(
                "👨‍👩‍👧 Хочу помочь близкому", callback_data="situation_relative"
            )
        ],
        [
            InlineKeyboardButton(
                "💑 Мы с партнёром в кризисе", callback_data="situation_crisis"
            )
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_main_menu_keyboard() -> InlineKeyboardMarkup:
    """Главное меню."""
    keyboard = [
        [InlineKeyboardButton("🆘 Экстренная помощь", callback_data="menu_emergency")],
        [InlineKeyboardButton("📋 Оценить ситуацию", callback_data="menu_assessment")],
        [
            InlineKeyboardButton(
                "💪 Хочу измениться", callback_data="menu_aggressor"
            )
        ],
        [
            InlineKeyboardButton(
                "👨‍👩‍👧 Помочь близкому", callback_data="menu_relatives"
            )
        ],
        [InlineKeyboardButton("📚 База знаний", callback_data="menu_knowledge")],
        [InlineKeyboardButton("📞 Контакты помощи", callback_data="menu_contacts")],
        [InlineKeyboardButton("⚙️ Безопасность", callback_data="menu_safety")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_emergency_status_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура статуса безопасности."""
    keyboard = [
        [
            InlineKeyboardButton(
                "🔴 Нет, мне угрожают", callback_data="emergency_danger"
            )
        ],
        [
            InlineKeyboardButton(
                "🟡 Да, но может вернуться", callback_data="emergency_risk"
            )
        ],
        [InlineKeyboardButton("🟢 Да, я в безопасности", callback_data="emergency_safe")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_emergency_safe_options_keyboard() -> InlineKeyboardMarkup:
    """Опции когда пользователь в безопасности."""
    keyboard = [
        [InlineKeyboardButton("📋 Понять свои права и опции", callback_data="safe_rights")],
        [InlineKeyboardButton("📞 Получить контакты помощи", callback_data="safe_contacts")],
        [InlineKeyboardButton("💬 Поговорить о том, что произошло", callback_data="safe_talk")],
        [InlineKeyboardButton("📝 Составить план безопасности", callback_data="safe_plan")],
        [InlineKeyboardButton("🏠 Главное меню", callback_data="main_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_assessment_checklist_keyboard() -> InlineKeyboardMarkup:
    """Начало чеклиста оценки ситуации."""
    keyboard = [
        [InlineKeyboardButton("📋 Пройти чеклист", callback_data="assessment_start")],
        [InlineKeyboardButton("🏠 Главное меню", callback_data="main_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_yes_no_keyboard(prefix: str) -> InlineKeyboardMarkup:
    """Клавиатура да/нет."""
    keyboard = [
        [
            InlineKeyboardButton("Да", callback_data=f"{prefix}_yes"),
            InlineKeyboardButton("Нет", callback_data=f"{prefix}_no"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_knowledge_menu_keyboard() -> InlineKeyboardMarkup:
    """Меню базы знаний."""
    keyboard = [
        [
            InlineKeyboardButton(
                "🧠 Психологическое насилие", callback_data="article_psychological"
            )
        ],
        [InlineKeyboardButton("📖 Виды насилия", callback_data="article_types")],
        [InlineKeyboardButton("🔄 Цикл насилия", callback_data="article_cycle")],
        [InlineKeyboardButton("👨 Мужчины — тоже жертвы", callback_data="article_men_victims")],
        [
            InlineKeyboardButton(
                "👩 Женщины-агрессоры", callback_data="article_women_aggressors"
            )
        ],
        [InlineKeyboardButton("🔄 Токсичная динамика", callback_data="article_toxic_dynamics")],
        [
            InlineKeyboardButton(
                "🚪 Почему сложно уйти", callback_data="article_why_hard_to_leave"
            )
        ],
        [InlineKeyboardButton("📋 План безопасности", callback_data="article_safety_plan")],
        [InlineKeyboardButton("🏠 Главное меню", callback_data="main_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_back_to_menu_keyboard() -> InlineKeyboardMarkup:
    """Кнопка возврата в меню."""
    keyboard = [
        [InlineKeyboardButton("🏠 Главное меню", callback_data="main_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_back_to_knowledge_keyboard() -> InlineKeyboardMarkup:
    """Кнопка возврата в базу знаний."""
    keyboard = [
        [InlineKeyboardButton("📚 База знаний", callback_data="menu_knowledge")],
        [InlineKeyboardButton("🏠 Главное меню", callback_data="main_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_aggressor_frequency_keyboard() -> InlineKeyboardMarkup:
    """Частота агрессивного поведения."""
    keyboard = [
        [InlineKeyboardButton("Впервые", callback_data="aggressor_first")],
        [InlineKeyboardButton("Было раньше, но редко", callback_data="aggressor_rare")],
        [InlineKeyboardButton("Происходит регулярно", callback_data="aggressor_regular")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_aggressor_alcohol_keyboard() -> InlineKeyboardMarkup:
    """Вопрос об алкоголе."""
    keyboard = [
        [InlineKeyboardButton("Да", callback_data="aggressor_alcohol_yes")],
        [InlineKeyboardButton("Нет", callback_data="aggressor_alcohol_no")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_relative_asked_keyboard() -> InlineKeyboardMarkup:
    """Просил ли близкий о помощи."""
    keyboard = [
        [InlineKeyboardButton("Да, просил(а) совета", callback_data="relative_asked_yes")],
        [
            InlineKeyboardButton(
                "Нет, но я вижу что плохо", callback_data="relative_asked_no_see"
            )
        ],
        [
            InlineKeyboardButton(
                "Нет, говорит что всё хорошо", callback_data="relative_asked_no_ok"
            )
        ],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_relative_danger_keyboard() -> InlineKeyboardMarkup:
    """Есть ли угроза жизни у близкого."""
    keyboard = [
        [InlineKeyboardButton("Да, физическое насилие/угрозы", callback_data="relative_danger_yes")],
        [InlineKeyboardButton("Нет, но отношения токсичные", callback_data="relative_danger_no")],
        [InlineKeyboardButton("Не уверен(а)", callback_data="relative_danger_unsure")],
    ]
    return InlineKeyboardMarkup(keyboard)


def get_safety_options_keyboard() -> InlineKeyboardMarkup:
    """Опции безопасности."""
    keyboard = [
        [InlineKeyboardButton("🔒 Как пользоваться безопасно", callback_data="safety_tips")],
        [InlineKeyboardButton("📱 Цифровая безопасность", callback_data="safety_digital")],
        [InlineKeyboardButton("🏠 Главное меню", callback_data="main_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)
