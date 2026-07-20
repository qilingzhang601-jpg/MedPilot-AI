"""
文件名：ai_advice_card.py
功能说明：AIAdviceCard — AI 学习建议卡片
创建日期：2026-07-19
"""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.app_button import AppButton
from src.ui.theme import ThemeColors, ThemeFonts, ThemeDimens
from src.ui.icons import AppIcons


class AIAdviceCard(GlassCard):
    """AI 学习建议卡片"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(120)
        self.setStyleSheet(
            "QFrame#glassCard { background-color: rgba(255,255,255,0.72); }"
        )
        self._build()

    def _build(self):
        vbox = QVBoxLayout(self)
        vbox.setContentsMargins(24, 20, 24, 20)
        vbox.setSpacing(ThemeDimens.ITEM_SPACING)

        # 标题
        header = QHBoxLayout()
        header.setSpacing(8)
        icon = QLabel(AppIcons.AI)
        icon.setStyleSheet("font-size: 16px; background: transparent;")
        header.addWidget(icon)
        title = QLabel("AI 学习建议")
        title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px; font-weight: bold;"
            f"background: transparent;"
        )
        header.addWidget(title)
        header.addStretch()
        badge = QLabel("AI")
        badge.setStyleSheet(
            f"background-color: {ThemeColors.AI_INDIGO}18;"
            f"color: {ThemeColors.AI_INDIGO};"
            f"font-size: {ThemeFonts.SIZE_XS}px; font-weight: bold;"
            f"border-radius: 4px; padding: 2px 6px;"
        )
        header.addWidget(badge)
        vbox.addLayout(header)

        # 建议内容
        self._advice_text = QLabel(
            "建议今天优先复习呼吸系统章节，\n完成后挑战内分泌系统新题。"
        )
        self._advice_text.setWordWrap(True)
        self._advice_text.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_BODY}px;"
            f"background: transparent; line-height: 1.6;"
        )
        vbox.addWidget(self._advice_text)

        # 操作行
        action_row = QHBoxLayout()
        action_row.setSpacing(ThemeDimens.ITEM_SPACING)

        self._subject_label = QLabel("📚 推荐：病理学")
        self._subject_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT};"
            f"font-size: {ThemeFonts.SIZE_SM}px; background: transparent;"
        )
        action_row.addWidget(self._subject_label)
        action_row.addStretch()

        self._action_btn = AppButton("开始学习", variant=AppButton.PRIMARY)
        action_row.addWidget(self._action_btn)

        vbox.addLayout(action_row)

    def setAdvice(self, text: str, subject: str = ""):
        self._advice_text.setText(text)
        if subject:
            self._subject_label.setText(f"📚 推荐：{subject}")

    def actionButton(self):
        return self._action_btn
