"""
文件名：progress_card.py
功能说明：ProgressCard — 今日学习进度卡片
创建日期：2026-07-19
"""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QProgressBar
from PyQt6.QtCore import Qt

from src.ui.widgets.glass_card import GlassCard
from src.ui.theme import ThemeColors, ThemeFonts, ThemeDimens
from src.ui.icons import AppIcons


class ProgressCard(GlassCard):
    """今日学习进度卡片"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(120)
        self._build()

    def _build(self):
        vbox = QVBoxLayout(self)
        vbox.setContentsMargins(24, 20, 24, 20)
        vbox.setSpacing(ThemeDimens.ITEM_SPACING)

        # 标题
        header = QHBoxLayout()
        header.setSpacing(8)
        icon = QLabel(AppIcons.PROGRESS)
        icon.setStyleSheet("font-size: 16px; background: transparent;")
        header.addWidget(icon)
        title = QLabel("今日学习进度")
        title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px; font-weight: bold;"
            f"background: transparent;"
        )
        header.addWidget(title)
        header.addStretch()
        self._percent_label = QLabel("0%")
        self._percent_label.setStyleSheet(
            f"color: {ThemeColors.PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_XL}px; font-weight: bold;"
            f"background: transparent;"
        )
        header.addWidget(self._percent_label)
        vbox.addLayout(header)

        # 进度条
        self._progress = QProgressBar()
        self._progress.setFixedHeight(8)
        self._progress.setTextVisible(False)
        self._progress.setStyleSheet(
            f"QProgressBar {{"
            f"  background-color: {ThemeColors.GRAY_200};"
            f"  border: none; border-radius: 4px;"
            f"}}"
            f"QProgressBar::chunk {{"
            f"  background-color: {ThemeColors.PRIMARY};"
            f"  border-radius: 4px;"
            f"}}"
        )
        vbox.addWidget(self._progress)

        # 统计行
        stats = QHBoxLayout()
        stats.setSpacing(ThemeDimens.ITEM_SPACING)

        self._today_label = QLabel("今日 0 题")
        self._today_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px; background: transparent;"
        )
        stats.addWidget(self._today_label)

        stats.addStretch()

        self._total_label = QLabel("累计 0 题")
        self._total_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT};"
            f"font-size: {ThemeFonts.SIZE_SM}px; background: transparent;"
        )
        stats.addWidget(self._total_label)

        vbox.addLayout(stats)

    def setProgress(self, today: int, total: int, rate: float):
        self._today_label.setText(f"今日 {today} 题")
        self._total_label.setText(f"累计 {total} 题")
        self._percent_label.setText(f"{int(rate * 100)}%")
        self._progress.setMaximum(100)
        self._progress.setValue(int(rate * 100))
