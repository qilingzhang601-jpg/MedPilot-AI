"""
RecentStudy — 最近学习卡片
创建日期：2026-07-21
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel, QWidget

from src.ui.widgets.glass_card import GlassCard
from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts
from src.ui.icons import AppIcons


class RecentStudy(GlassCard):
    """最近学习 — 显示最近学习的章节条目"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(80)
        vbox = QVBoxLayout(self)
        vbox.setContentsMargins(24, 20, 24, 20); vbox.setSpacing(12)

        title_row = QHBoxLayout(); title_row.setSpacing(8)
        icon = QLabel(AppIcons.CLOCK); icon.setStyleSheet("font-size: 16px; background: transparent;")
        title_row.addWidget(icon)
        title = QLabel("最近学习"); title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY}; font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold; background: transparent;")
        title_row.addWidget(title); title_row.addStretch()
        vbox.addLayout(title_row)

        self._content_layout = QVBoxLayout(); self._content_layout.setSpacing(8)
        vbox.addLayout(self._content_layout)

    def add_item(self, chapter_name: str, time_ago: str):
        item = QWidget()
        item.setStyleSheet(f"QWidget {{ background-color: {ThemeColors.GRAY_100}; border-radius: 10px; }}")
        row = QHBoxLayout(item); row.setContentsMargins(16, 12, 16, 12); row.setSpacing(12)
        il = QLabel(AppIcons.EXPLAIN); il.setStyleSheet("font-size: 16px; background: transparent;"); row.addWidget(il)
        nl = QLabel(chapter_name); nl.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY}; font-size: {ThemeFonts.SIZE_BODY}px;"
            f"font-weight: bold; background: transparent;"); row.addWidget(nl)
        row.addStretch()
        tl = QLabel(time_ago); tl.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT}; font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"); row.addWidget(tl)
        self._content_layout.addWidget(item)

    def clear_items(self):
        while self._content_layout.count():
            item = self._content_layout.takeAt(0)
            if item.widget(): item.widget().deleteLater()
