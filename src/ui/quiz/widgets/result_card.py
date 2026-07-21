"""
ResultCard — 答题完成结果卡片（环形图 + 统计 + 提示 + 返回按钮）
创建日期：2026-07-20
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel
from PyQt6.QtCore import Qt, pyqtSignal

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.donut_chart import DonutChart
from src.ui.widgets.app_button import AppButton
from src.ui.theme import ThemeColors, ThemeFonts
from src.ui.design_system import Spacing


class ResultCard(GlassCard):
    """答题完成结果卡片"""

    back_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("QFrame#glassCard { background-color: rgba(255,255,255,0.70); }")
        self._build()
        self.setVisible(False)

    def _build(self):
        vbox = QVBoxLayout(self)
        vbox.setContentsMargins(32, 24, 32, 24); vbox.setSpacing(12)
        vbox.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self._title = QLabel(); self._title.setStyleSheet(
            f"font-size: {ThemeFonts.SIZE_XL}px; font-weight: bold; color: {ThemeColors.TEXT_PRIMARY};")
        self._title.setAlignment(Qt.AlignmentFlag.AlignCenter); vbox.addWidget(self._title)

        self._donut = DonutChart(value=0.0, color=ThemeColors.SUCCESS, size=100, ring_width=8)
        vbox.addWidget(self._donut, alignment=Qt.AlignmentFlag.AlignCenter)

        self._detail = QLabel(); self._detail.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY}; font-size: {ThemeFonts.SIZE_BODY}px;")
        self._detail.setAlignment(Qt.AlignmentFlag.AlignCenter); vbox.addWidget(self._detail)

        self._hint = QLabel(); self._hint.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT}; font-size: {ThemeFonts.SIZE_SM}px;")
        self._hint.setAlignment(Qt.AlignmentFlag.AlignCenter); vbox.addWidget(self._hint)

        btn_row = QHBoxLayout(); btn_row.setAlignment(Qt.AlignmentFlag.AlignCenter); btn_row.setSpacing(12)
        back_btn = AppButton("返回章节列表", variant=AppButton.SECONDARY)
        back_btn.clicked.connect(self.back_clicked.emit); btn_row.addWidget(back_btn)
        vbox.addLayout(btn_row)

    def show_result(self, correct: int, total: int, session_type: str):
        rate = correct / total if total > 0 else 0.0
        self._donut.set_value(rate)
        self._detail.setText(f"答对 {correct} 题 / 共 {total} 题")

        if session_type == "review":
            self._title.setText("📌 复习完成！")
            self._hint.setText("掌握得很好，继续保持！" if rate >= 0.9 else
                "继续加油，这些题目还会再次出现" if rate >= 0.6 else "别灰心，反复练习是记忆的关键")
        else:
            if rate >= 0.9:    self._title.setText("🎉 太棒了！"); self._hint.setText("你对本章节掌握得非常好")
            elif rate >= 0.6:  self._title.setText("👍 不错！"); self._hint.setText("已达到解锁下一关的要求")
            else:              self._title.setText("💪 继续加油"); self._hint.setText("建议多复习几遍再挑战下一关")
        self.setVisible(True)
