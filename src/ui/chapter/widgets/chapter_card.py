"""
ChapterCard — 章节卡片（GlassCard + 名称 + 环形图 + 统计 + 按钮）
创建日期：2026-07-21
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel
from PyQt6.QtCore import Qt, pyqtSignal

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.donut_chart import DonutChart
from src.ui.widgets.app_button import AppButton
from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts
from src.ui.icons import AppIcons


class ChapterCard(GlassCard):
    """章节卡片 — 包含名称、环形进度图、统计、操作按钮"""

    start_clicked = pyqtSignal(int, str)  # chapter_id, chapter_name

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(210)
        self._chapter_id = None
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(ThemeDimens.ITEM_SPACING)

        header = QHBoxLayout()
        self._name_label = QLabel()
        self._name_label.setObjectName("chapterName")
        header.addWidget(self._name_label); header.addStretch()
        self._lock_icon = QLabel(); self._lock_icon.setStyleSheet("font-size: 16px; background: transparent;")
        header.addWidget(self._lock_icon)
        layout.addLayout(header)

        self._donut = DonutChart(value=0.0, color=ThemeColors.SUCCESS,
            size=ThemeDimens.DONUT_SIZE_SM, ring_width=6, font_size=ThemeFonts.SIZE_SM)
        layout.addWidget(self._donut, alignment=Qt.AlignmentFlag.AlignCenter)

        self._stats_label = QLabel(); self._stats_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._stats_label.setObjectName("chapterStats")
        layout.addWidget(self._stats_label)

        layout.addStretch()

        self._btn = AppButton("开始练习", variant=AppButton.PRIMARY)
        self._btn.clicked.connect(lambda: self.start_clicked.emit(self._chapter_id, self._name_label.text()))
        layout.addWidget(self._btn)

    def set_chapter(self, ch: dict, is_locked: bool = False):
        self._chapter_id = ch["id"]
        self._name_label.setText(ch["name"])
        rate = ch.get("correct_rate", 0.0); count = ch["question_count"]

        if is_locked:
            self.setStyleSheet("QFrame#glassCard { background-color: rgba(255,255,255,0.30); }")
            self._lock_icon.setText(AppIcons.LOCK)
            self._donut._color = ThemeColors.TEXT_HINT; self._donut.set_value(rate)
            self._stats_label.setObjectName("chapterLocked")
            self._stats_label.setText(f"{AppIcons.LOCK} 需先完成上一关（正确率 ≥60%）")
            self._btn.setText("未解锁"); self._btn.setEnabled(False)
        else:
            self.setStyleSheet("")
            self._lock_icon.setText("")
            self._donut._color = ThemeColors.SUCCESS; self._donut.set_value(rate)
            self._stats_label.setObjectName("chapterStats")
            self._stats_label.setText(f"{count} 题 · 正确率 {int(rate * 100)}%")
            if count > 0:
                self._btn.setText("开始练习"); self._btn.setEnabled(True)
            else:
                self._btn.setText("暂无题目"); self._btn.setEnabled(False)
