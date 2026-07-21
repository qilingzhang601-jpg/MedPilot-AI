"""
StatCard — 统计卡片（icon + label + value + accent），Dashboard / Analytics 统一使用
创建日期：2026-07-21
"""

from PyQt6.QtWidgets import QVBoxLayout, QLabel
from PyQt6.QtCore import Qt

from src.ui.widgets.glass_card import GlassCard
from src.ui.theme import ThemeColors, ThemeFonts


class StatCard(GlassCard):
    """统一统计卡片 — 替代 home_page._build_info_card 和 analytics_page._build_stat_card"""

    def __init__(self, icon: str = "", label: str = "", value: str = "",
                 accent: str = ThemeColors.PRIMARY, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(110)
        vbox = QVBoxLayout(self)
        vbox.setContentsMargins(20, 16, 20, 16); vbox.setSpacing(8)

        self._icon_lbl = QLabel(icon)
        self._icon_lbl.setStyleSheet(f"font-size: 22px; background: transparent; color: {accent};")
        vbox.addWidget(self._icon_lbl)

        self._label_lbl = QLabel(label)
        self._label_lbl.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY}; font-size: {ThemeFonts.SIZE_SM}px; background: transparent;")
        vbox.addWidget(self._label_lbl)

        self._value_lbl = QLabel(value)
        self._value_lbl.setStyleSheet(
            f"color: {accent}; font-size: {ThemeFonts.SIZE_LG}px; font-weight: bold; background: transparent;")
        vbox.addWidget(self._value_lbl)

    def set_value(self, text: str): self._value_lbl.setText(text)
    def set_label(self, text: str): self._label_lbl.setText(text)
    def set_accent(self, color: str):
        self._icon_lbl.setStyleSheet(f"font-size: 22px; background: transparent; color: {color};")
        self._value_lbl.setStyleSheet(
            f"color: {color}; font-size: {ThemeFonts.SIZE_LG}px; font-weight: bold; background: transparent;")
