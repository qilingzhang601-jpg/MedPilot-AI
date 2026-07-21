"""
src.ui.theme — 向后兼容 re-export
所有 import from src.ui.theme 保持不变
"""

from .colors import ThemeColors
from .fonts import ThemeFonts
from .dimens import ThemeDimens
from .shadow import create_shadow, ThemeShadow
from .qss import build_global_qss
from .greeting import get_greeting
from .animation import ThemeAnimation
