"""
文件名：subject_progress_card.py
功能说明：SubjectProgressCard — 科目学习进度卡片（含环形图）
创建日期：2026-07-19
"""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel
from PyQt6.QtCore import Qt

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.donut_chart import DonutChart
from src.ui.theme import ThemeColors, ThemeFonts, ThemeDimens
from src.ui.icons import AppIcons


class SubjectProgressCard(GlassCard):
    """科目学习进度卡片"""

    _ACCENT_MAP = {
        "西医综合": ThemeColors.SUBJECT_MEDICAL,
        "考研英语": ThemeColors.SUBJECT_ENGLISH,
        "考研政治": ThemeColors.SUBJECT_POLITICS,
    }

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(200)
        self._build()

    def _build(self):
        vbox = QVBoxLayout(self)
        vbox.setContentsMargins(20, 18, 20, 18)
        vbox.setSpacing(ThemeDimens.ITEM_SPACING)
        vbox.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # 科目名
        self._name_label = QLabel()
        self._name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._name_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px; font-weight: bold;"
            f"background: transparent;"
        )
        vbox.addWidget(self._name_label)

        # 环形图
        self._donut = DonutChart(
            value=0.0,
            color=ThemeColors.PRIMARY,
            size=ThemeDimens.DONUT_SIZE_SM,
            ring_width=6,
            font_size=ThemeFonts.SIZE_SM,
        )
        vbox.addWidget(self._donut, alignment=Qt.AlignmentFlag.AlignCenter)

        # 统计文字
        self._stats_label = QLabel()
        self._stats_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._stats_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px; background: transparent;"
        )
        vbox.addWidget(self._stats_label)

        # 图标
        self._icon_label = QLabel()
        self._icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._icon_label.setStyleSheet("font-size: 24px; background: transparent;")
        vbox.addWidget(self._icon_label)

    def setSubject(self, name: str, icon: str, question_count: int, correct_rate: float):
        accent = self._ACCENT_MAP.get(name, ThemeColors.PRIMARY)
        self._icon_label.setText(icon)
        self._name_label.setText(name)
        self._stats_label.setText(f"{question_count} 题 · 正确率 {int(correct_rate * 100)}%")
        self._donut.set_value(correct_rate)
        self._donut._color = accent
        self._donut.repaint()

    def donut(self):
        return self._donut
