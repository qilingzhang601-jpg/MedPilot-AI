"""
AnswerSheet — 答题卡（题号网格 + 状态指示）
创建日期：2026-07-21
"""

from PyQt6.QtWidgets import (
    QWidget, QGridLayout, QPushButton, QLabel, QVBoxLayout, QHBoxLayout,
)
from PyQt6.QtCore import Qt, pyqtSignal

from src.ui.widgets.glass_card import GlassCard
from src.ui.theme import ThemeColors, ThemeFonts
from src.ui.design_system import Spacing, Radius


class AnswerSheet(GlassCard):
    """答题卡 — 题号网格，点击跳转"""

    question_clicked = pyqtSignal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("QFrame#glassCard { background-color: rgba(255,255,255,0.70); }")
        self._total = 0
        self._answered: set = set()
        self._marked: set = set()
        self._current_idx = 0
        self._buttons: list[QPushButton] = []
        self._build()

    def _build(self):
        vbox = QVBoxLayout(self); vbox.setContentsMargins(16, 12, 16, 12); vbox.setSpacing(8)

        # 图例行
        legend = QHBoxLayout(); legend.setSpacing(Spacing.LG)
        for color, text in [(ThemeColors.PRIMARY, "● 当前"), (ThemeColors.SUCCESS, "● 已答"),
                            (ThemeColors.WARNING, "★ 标记"), (ThemeColors.GRAY_300, "○ 未答")]:
            lbl = QLabel(text); lbl.setStyleSheet(f"color: {color}; font-size: {ThemeFonts.SIZE_XS}px; background: transparent;")
            legend.addWidget(lbl)
        legend.addStretch()
        vbox.addLayout(legend)

        # 题号网格
        self._grid = QGridLayout(); self._grid.setSpacing(4)
        vbox.addLayout(self._grid)

    def init_sheet(self, total: int):
        """初始化答题卡网格"""
        self._total = total
        self._answered.clear(); self._marked.clear(); self._current_idx = 0
        # 清空旧按钮
        while self._grid.count():
            item = self._grid.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        self._buttons.clear()

        COLS = 10
        for i in range(total):
            btn = QPushButton(str(i + 1))
            btn.setFixedSize(32, 32); btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda checked, idx=i: self.question_clicked.emit(idx))
            self._buttons.append(btn)
            self._grid.addWidget(btn, i // COLS, i % COLS)
        self._refresh_styles()

    def update_state(self, current_idx: int, answered: set, marked: set):
        self._current_idx = current_idx
        self._answered = answered
        self._marked = marked
        self._refresh_styles()

    def _refresh_styles(self):
        for i, btn in enumerate(self._buttons):
            qid = i + 1
            if i == self._current_idx:
                bg, border, color = ThemeColors.PRIMARY_BG, ThemeColors.PRIMARY, ThemeColors.PRIMARY
            elif qid in self._marked:
                bg, border, color = ThemeColors.WARNING_LIGHT, ThemeColors.WARNING, ThemeColors.WARNING
            elif qid in self._answered:
                bg, border, color = ThemeColors.SUCCESS_BG, ThemeColors.SUCCESS, ThemeColors.SUCCESS
            else:
                bg, border, color = "transparent", ThemeColors.GRAY_300, ThemeColors.TEXT_HINT
            btn.setStyleSheet(
                f"QPushButton {{ background: {bg}; border: 1px solid {border};"
                f"border-radius: {Radius.SM}px; color: {color};"
                f"font-size: {ThemeFonts.SIZE_XS}px; font-weight: bold; }}"
                f"QPushButton:hover {{ border-color: {ThemeColors.PRIMARY}; }}")
