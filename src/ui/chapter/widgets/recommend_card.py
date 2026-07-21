"""
RecommendCard — 今日推荐卡片
创建日期：2026-07-21
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel
from PyQt6.QtCore import pyqtSignal

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.app_button import AppButton
from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts
from src.ui.icons import AppIcons


class RecommendCard(GlassCard):
    """今日推荐 — 推荐章节 + 进度 + 继续学习按钮"""

    start_clicked = pyqtSignal(int, str)  # chapter_id, chapter_name

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(130)
        self.setStyleSheet("QFrame#glassCard { background-color: rgba(255,255,255,0.70); }")
        self._chapter_id = None; self._chapter_name = ""
        self._build()

    def _build(self):
        vbox = QVBoxLayout(self)
        vbox.setContentsMargins(24, 20, 24, 20); vbox.setSpacing(0)

        title_row = QHBoxLayout(); title_row.setSpacing(8)
        icon = QLabel(AppIcons.TARGET); icon.setStyleSheet("font-size: 16px; background: transparent;")
        title_row.addWidget(icon)
        title = QLabel("今日推荐"); title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY}; font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold; background: transparent;")
        title_row.addWidget(title); title_row.addStretch()
        vbox.addLayout(title_row); vbox.addSpacing(14)

        content_row = QHBoxLayout(); content_row.setSpacing(ThemeDimens.ITEM_SPACING)
        info_col = QVBoxLayout(); info_col.setSpacing(4)
        info_row = QHBoxLayout(); info_row.setSpacing(8)
        book_icon = QLabel(AppIcons.BOOK); book_icon.setStyleSheet("font-size: 18px; background: transparent;")
        info_row.addWidget(book_icon)
        self._sub_label = QLabel("继续学习 · 病理学")
        self._sub_label.setStyleSheet(f"color: {ThemeColors.TEXT_PRIMARY}; font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold; background: transparent;")
        info_row.addWidget(self._sub_label); info_col.addLayout(info_row)
        self._progress_label = QLabel("学习进度：78%")
        self._progress_label.setStyleSheet(f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px; background: transparent;")
        info_col.addWidget(self._progress_label)
        content_row.addLayout(info_col, 1)
        self._btn = AppButton("继续学习", variant=AppButton.PRIMARY)
        self._btn.clicked.connect(lambda: self.start_clicked.emit(self._chapter_id, self._chapter_name))
        content_row.addWidget(self._btn)
        vbox.addLayout(content_row)

    def set_chapter(self, chapter_id: int, chapter_name: str):
        self._chapter_id = chapter_id; self._chapter_name = chapter_name
        self._sub_label.setText(f"继续学习 · {chapter_name}")
