"""
文件名：ai_score_card.py
功能说明：AIScoreCard — Dashboard V2 AI 学习评分卡片
创建日期：2026-07-18
"""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel
from PyQt6.QtCore import Qt

from src.ui.theme import ThemeColors, ThemeFonts, ThemeDimens


class AIScoreCard(QWidget):
    """
    AI 学习评分卡片。

    布局：
        ┌─────────────────────────┐
        │  🤖 AI Learning Score   │
        │                         │
        │       92                │
        │     Excellent           │
        │   超过 92% 的考生        │
        └─────────────────────────┘

    用法：
        card = AIScoreCard()
        card.setScore(92)
        card.setLevel("Excellent")
        card.setHint("超过92%的考生")
    """

    def __init__(self, parent: QWidget = None):
        super().__init__(parent)
        self.setObjectName("aiScoreCard")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 20)
        layout.setSpacing(0)

        # ── 标题行 ─────────────────────────────────
        header = QHBoxLayout()
        header.setSpacing(8)

        icon = QLabel("🤖")
        icon.setStyleSheet("font-size: 16px; background: transparent;")
        header.addWidget(icon)

        title = QLabel("AI Learning Score")
        title.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        header.addWidget(title)
        header.addStretch()

        # AI 角标
        badge = QLabel("AI")
        badge.setStyleSheet(
            f"background-color: {ThemeColors.AI_BLUE}22;"
            f"color: {ThemeColors.AI_BLUE};"
            f"font-size: {ThemeFonts.SIZE_XS}px;"
            f"font-weight: bold;"
            f"border-radius: 4px;"
            f"padding: 2px 6px;"
        )
        header.addWidget(badge)
        layout.addLayout(header)

        layout.addSpacing(12)

        # ── 分数 ────────────────────────────────────
        self._score_label = QLabel("92")
        self._score_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._score_label.setStyleSheet(
            f"color: {ThemeColors.AI_BLUE};"
            f"font-size: {ThemeFonts.SIZE_HERO}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        layout.addWidget(self._score_label)

        # ── 等级 ────────────────────────────────────
        self._level_label = QLabel("Excellent")
        self._level_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._level_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        layout.addWidget(self._level_label)

        layout.addSpacing(4)

        # ── 提示 ────────────────────────────────────
        self._hint_label = QLabel("超过92%的考生")
        self._hint_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._hint_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT};"
            f"font-size: {ThemeFonts.SIZE_XS}px;"
            f"background: transparent;"
        )
        layout.addWidget(self._hint_label)

    # ── API ──────────────────────────────────────────

    def setScore(self, value: int):
        self._score_label.setText(str(value))

    def setLevel(self, text: str):
        self._level_label.setText(text)

    def setHint(self, text: str):
        self._hint_label.setText(text)
