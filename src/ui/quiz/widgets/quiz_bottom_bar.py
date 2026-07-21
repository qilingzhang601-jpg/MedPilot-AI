"""
QuizBottomBar — 答题底部栏（上一题/收藏/解析/下一题/正确率）
创建日期：2026-07-20
"""

from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel
from PyQt6.QtCore import Qt, pyqtSignal

from src.ui.widgets.app_button import AppButton
from src.ui.theme import ThemeColors, ThemeFonts
from src.ui.design_system import Spacing
from src.ui.icons import AppIcons


class QuizBottomBar(QWidget):
    """答题底部导航栏 — 纯 UI，不持业务状态"""

    prev_clicked    = pyqtSignal()
    next_clicked    = pyqtSignal()
    bookmark_clicked = pyqtSignal()
    explanation_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("quizBottomBar")
        self.setFixedHeight(64)
        self.setStyleSheet(
            f"QWidget#quizBottomBar {{"
            f"  background: {ThemeColors.TOPBAR_BG};"
            f"  border-top: 1px solid {ThemeColors.DIVIDER};"
            f"}}"
        )
        self._build()

    def _build(self):
        hbox = QHBoxLayout(self)
        hbox.setContentsMargins(24, 0, 24, 0); hbox.setSpacing(12)
        hbox.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        self._prev_btn = AppButton("上一题", variant=AppButton.GHOST)
        self._prev_btn.clicked.connect(self.prev_clicked.emit)
        hbox.addWidget(self._prev_btn)
        hbox.addStretch()

        self._accuracy_label = QLabel("正确率 --%")
        self._accuracy_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY}; font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent; padding-right: 16px;"
        )
        hbox.addWidget(self._accuracy_label)

        self._bookmark_btn = AppButton(f"{AppIcons.STAR} 收藏", variant=AppButton.GHOST)
        self._bookmark_btn.clicked.connect(self.bookmark_clicked.emit)
        hbox.addWidget(self._bookmark_btn)

        self._explanation_btn = AppButton(f"{AppIcons.EXPLAIN} 解析", variant=AppButton.GHOST)
        self._explanation_btn.clicked.connect(self.explanation_clicked.emit)
        hbox.addWidget(self._explanation_btn)

        self._next_btn = AppButton("下一题", variant=AppButton.PRIMARY)
        self._next_btn.clicked.connect(self.next_clicked.emit)
        hbox.addWidget(self._next_btn)

    # ── Public API ─────────────────────────────────────

    def set_prev_enabled(self, en: bool): self._prev_btn.setEnabled(en)
    def set_bookmarked(self, b: bool):
        if b:
            self._bookmark_btn.setText(f"{AppIcons.STAR_FILLED} 已收藏")
            self._bookmark_btn.setVariant(AppButton.PRIMARY)
        else:
            self._bookmark_btn.setText(f"{AppIcons.STAR} 收藏")
            self._bookmark_btn.setVariant(AppButton.GHOST)
    def set_is_last(self, last: bool):
        self._next_btn.setText(" 完成" if last else "下一题")
    def set_accuracy(self, correct: int, total: int):
        if total == 0:
            self._accuracy_label.setText("正确率 --%")
        else:
            self._accuracy_label.setText(f"正确率 {int(correct/total*100)}%")

    # 暴露子控件给控制器
    def prev_btn(self): return self._prev_btn
    def next_btn(self): return self._next_btn
    def bookmark_btn(self): return self._bookmark_btn
    def explanation_btn(self): return self._explanation_btn
    def accuracy_label(self): return self._accuracy_label
