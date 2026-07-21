"""
QuestionCard — 题干卡片（GlassCard + 标签行 + 收藏标记 + 题干正文）
创建日期：2026-07-20
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel

from src.ui.widgets.glass_card import GlassCard
from src.ui.theme import ThemeColors, ThemeFonts
from src.ui.design_system import Radius
from src.ui.icons import AppIcons


class QuestionCard(GlassCard):
    """题干展示卡片"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("questionCard")
        self.setMinimumHeight(100)
        self.setStyleSheet(
            "QFrame#glassCard { background-color: rgba(255,255,255,0.72); }"
        )
        self._build()

    def _build(self):
        vbox = QVBoxLayout(self)
        vbox.setContentsMargins(28, 20, 28, 24)
        vbox.setSpacing(12)

        tag_row = QHBoxLayout()
        tag_row.setSpacing(8)
        tag = QLabel(f"  {AppIcons.QUESTION}  题目")
        tag.setFixedHeight(26)
        tag.setStyleSheet(
            f"background-color: {ThemeColors.PRIMARY_BG};"
            f"color: {ThemeColors.PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_XS}px; font-weight: bold;"
            f"border-radius: {Radius.SM}px; padding: 3px 12px;"
        )
        tag_row.addWidget(tag)

        self._bookmark_icon = QLabel("")
        self._bookmark_icon.setStyleSheet(
            f"font-size: 16px; background: transparent; color: {ThemeColors.WARNING};"
        )
        tag_row.addWidget(self._bookmark_icon)
        tag_row.addStretch()
        vbox.addLayout(tag_row)

        self._stem_label = QLabel()
        self._stem_label.setWordWrap(True)
        self._stem_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_LG}px; line-height: 1.7;"
            f"background: transparent;"
        )
        vbox.addWidget(self._stem_label)

    def set_question(self, text: str): self._stem_label.setText(text)
    def set_bookmarked(self, b: bool):
        self._bookmark_icon.setText(AppIcons.STAR_FILLED if b else "")
    def stem_label(self): return self._stem_label
