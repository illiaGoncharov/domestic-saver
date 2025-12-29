"""Обработчики команд и сообщений."""

from src.handlers.start import get_start_handlers
from src.handlers.emergency import get_emergency_handlers
from src.handlers.assessment import get_assessment_handlers
from src.handlers.aggressor import get_aggressor_handlers
from src.handlers.relatives import get_relatives_handlers
from src.handlers.knowledge import get_knowledge_handlers
from src.handlers.safety import get_safety_handlers

__all__ = [
    "get_start_handlers",
    "get_emergency_handlers",
    "get_assessment_handlers",
    "get_aggressor_handlers",
    "get_relatives_handlers",
    "get_knowledge_handlers",
    "get_safety_handlers",
]
