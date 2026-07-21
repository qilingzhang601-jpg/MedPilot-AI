"""
SectionTitle — 节标题（icon + text），Dashboard / Analytics / Chapter 统一使用
创建日期：2026-07-21
"""

from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel

from src.ui.theme import ThemeColors, ThemeFonts


class SectionTitle(QWidget):
    """统一节标题 — icon + 文字 + 右侧自动留空"""

    def __init__(self, text: str, icon: str = "", parent=None):
        super().__init__(parent)
        self.setStyleSheet("background: transparent;")
        hbox = QHBoxLayout(self)
        hbox.setContentsMargins(0, 0, 0, 0); hbox.setSpacing(8)

        if icon:
            il = QLabel(icon); il.setStyleSheet("font-size: 18px; background: transparent;")
            hbox.addWidget(il)

        self._title = QLabel(text)
        self._title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY}; font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold; background: transparent;"
        )
        hbox.addWidget(self._title)
        hbox.addStretch()

    def set_text(self, text: str): self._title.setText(text)
