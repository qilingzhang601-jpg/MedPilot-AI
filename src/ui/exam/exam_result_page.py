"""
ExamResultPage — 考试成绩页（环形图 + 三列统计 + 评级 + 用时）
创建日期：2026-07-21
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel, QWidget
from PyQt6.QtCore import Qt, pyqtSignal

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.donut_chart import DonutChart
from src.ui.widgets.app_button import AppButton
from src.ui.widgets.section_title import SectionTitle
from src.ui.theme import ThemeColors, ThemeFonts
from src.ui.design_system import Spacing
from src.ui.icons import AppIcons


class ExamResultPage(QWidget):
    """考试成绩展示"""

    back_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("background: transparent;")
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0); root.setSpacing(Spacing.SECTION)
        root.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # 标题 + 评级
        card = GlassCard(); card.setStyleSheet("QFrame#glassCard { background-color: rgba(255,255,255,0.70); }")
        c = QVBoxLayout(card); c.setContentsMargins(32, 24, 32, 24); c.setSpacing(12)
        c.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self._title = QLabel(); self._title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._title.setStyleSheet(f"font-size: {ThemeFonts.SIZE_XL}px; font-weight: bold; color: {ThemeColors.TEXT_PRIMARY};")
        c.addWidget(self._title)

        self._donut = DonutChart(value=0.0, color=ThemeColors.SUCCESS, size=100, ring_width=8)
        c.addWidget(self._donut, alignment=Qt.AlignmentFlag.AlignCenter)

        self._detail = QLabel(); self._detail.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._detail.setStyleSheet(f"color: {ThemeColors.TEXT_SECONDARY}; font-size: {ThemeFonts.SIZE_BODY}px;")
        c.addWidget(self._detail)

        self._stats_row = QHBoxLayout(); self._stats_row.setAlignment(Qt.AlignmentFlag.AlignCenter); self._stats_row.setSpacing(Spacing.XL)
        c.addLayout(self._stats_row)

        self._hint = QLabel(); self._hint.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._hint.setStyleSheet(f"color: {ThemeColors.TEXT_HINT}; font-size: {ThemeFonts.SIZE_SM}px;")
        c.addWidget(self._hint)

        btn = AppButton("返回", variant=AppButton.SECONDARY); btn.clicked.connect(self.back_clicked.emit)
        c.addWidget(btn)
        root.addWidget(card)
        root.addStretch()

    def show_result(self, data: dict):
        total = data["total"]; correct = data["correct"]; rate = data["accuracy"]
        self._donut.set_value(rate)
        grade = data.get("grade", "-"); hint = data.get("hint", "")
        self._title.setText(
            f"🎉 优秀！" if rate >= 0.9 else f"👍 不错！" if rate >= 0.7 else
            f"📝 通过" if rate >= 0.6 else f"💪 继续加油")
        self._hint.setText(hint)
        self._detail.setText(
            f"答对 {correct}/{total} 题 · 正确率 {int(rate*100)}% · 评级 {grade}\n"
            f"用时 {data.get('time_taken', '--')} · {data.get('subject', '')}")

        while self._stats_row.count():
            item = self._stats_row.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        for lbl_text, val, color in [
            ("✅ 正确", str(correct), ThemeColors.SUCCESS),
            ("❌ 错误", str(data.get("incorrect", 0)), ThemeColors.ERROR),
            ("⏭ 未答", str(data.get("unanswered", 0)), ThemeColors.TEXT_HINT),
        ]:
            col = QVBoxLayout(); col.setAlignment(Qt.AlignmentFlag.AlignCenter)
            v = QLabel(val); v.setAlignment(Qt.AlignmentFlag.AlignCenter)
            v.setStyleSheet(f"color: {color}; font-size: {ThemeFonts.SIZE_XXL}px; font-weight: bold; background: transparent;")
            col.addWidget(v)
            l = QLabel(lbl_text); l.setAlignment(Qt.AlignmentFlag.AlignCenter)
            l.setStyleSheet(f"color: {ThemeColors.TEXT_HINT}; font-size: {ThemeFonts.SIZE_XS}px; background: transparent;")
            col.addWidget(l)
            self._stats_row.addLayout(col)
