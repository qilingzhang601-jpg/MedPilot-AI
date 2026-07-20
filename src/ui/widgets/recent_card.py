"""
文件名：recent_card.py
功能说明：RecentCard — 最近学习记录卡片
创建日期：2026-07-19
"""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel

from src.ui.widgets.glass_card import GlassCard
from src.ui.theme import ThemeColors, ThemeFonts, ThemeDimens
from src.ui.icons import AppIcons


class RecentCard(GlassCard):
    """最近学习记录卡片"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(100)
        self._build()

    def _build(self):
        vbox = QVBoxLayout(self)
        vbox.setContentsMargins(24, 20, 24, 20)
        vbox.setSpacing(ThemeDimens.ITEM_SPACING)

        # 标题
        header = QHBoxLayout()
        header.setSpacing(8)
        icon = QLabel(AppIcons.CLOCK)
        icon.setStyleSheet("font-size: 16px; background: transparent;")
        header.addWidget(icon)
        title = QLabel("最近学习")
        title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px; font-weight: bold;"
            f"background: transparent;"
        )
        header.addWidget(title)
        header.addStretch()
        vbox.addLayout(header)

        # 记录列表容器
        self._list_layout = QVBoxLayout()
        self._list_layout.setSpacing(6)
        vbox.addLayout(self._list_layout)

        # 空状态
        self._empty_label = QLabel("暂无学习记录，开始你的第一题吧！")
        self._empty_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT};"
            f"font-size: {ThemeFonts.SIZE_SM}px; background: transparent;"
        )
        self._list_layout.addWidget(self._empty_label)

    def setRecords(self, records: list[dict]):
        """设置记录列表，每项含 is_correct / subject_name / chapter_name / question_text"""
        self._clear_list()

        if not records:
            self._empty_label.setVisible(True)
            return

        self._empty_label.setVisible(False)
        for r in records:
            item = self._build_record_item(r)
            self._list_layout.addWidget(item)

    def _build_record_item(self, record: dict) -> QWidget:
        icon = AppIcons.SUCCESS if record.get("is_correct") else AppIcons.ERROR
        subject = record.get("subject_name", "")
        chapter = record.get("chapter_name", "")
        text = record.get("question_text", "")
        snippet = text[:28] + ("…" if len(text) > 28 else "")

        item = QWidget()
        item.setStyleSheet("background: transparent;")
        row = QHBoxLayout(item)
        row.setContentsMargins(0, 2, 0, 2)
        row.setSpacing(8)

        icon_lbl = QLabel(icon)
        icon_lbl.setStyleSheet("font-size: 14px; background: transparent;")
        row.addWidget(icon_lbl)

        content = QLabel(f"{subject} · {chapter}  {snippet}")
        content.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px; background: transparent;"
        )
        row.addWidget(content, 1)

        return item

    def _clear_list(self):
        while self._list_layout.count():
            item = self._list_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
