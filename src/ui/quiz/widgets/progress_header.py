"""
ProgressHeader — 答题顶部栏（返回按钮 + 章节名 + 题号 + 进度条）
创建日期：2026-07-20
"""

from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel, QPushButton, QProgressBar
from PyQt6.QtCore import Qt, pyqtSignal

from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts
from src.ui.icons import AppIcons


class ProgressHeader(QWidget):
    """答题顶部导航栏"""

    back_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("quizTopbar")
        self.setFixedHeight(ThemeDimens.TOPBAR_HEIGHT)
        self.setStyleSheet(
            f"QWidget#quizTopbar {{"
            f"  background: {ThemeColors.TOPBAR_BG};"
            f"  border-bottom: 1px solid {ThemeColors.DIVIDER};"
            f"}}"
        )
        self._build()

    def _build(self):
        hbox = QHBoxLayout(self)
        hbox.setContentsMargins(16, 0, 16, 0); hbox.setSpacing(16)

        back_btn = QPushButton(f"{AppIcons.BACK} 返回")
        back_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        back_btn.setStyleSheet(
            f"QPushButton {{ background: transparent; border: none;"
            f"color: {ThemeColors.PRIMARY}; font-size: {ThemeFonts.SIZE_BODY}px; padding: 4px 8px; }}"
            f"QPushButton:hover {{ color: {ThemeColors.PRIMARY_HOVER}; }}"
        )
        back_btn.clicked.connect(self.back_clicked.emit)
        hbox.addWidget(back_btn)

        self._chapter_label = QLabel()
        self._chapter_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY}; font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold; background: transparent;"
        )
        hbox.addWidget(self._chapter_label)
        hbox.addStretch()

        self._question_num = QLabel()
        self._question_num.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY}; font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent; padding-right: 12px;"
        )
        hbox.addWidget(self._question_num)

        self._progress = QProgressBar()
        self._progress.setFixedSize(120, 4); self._progress.setTextVisible(False)
        self._progress.setStyleSheet(
            f"QProgressBar {{ background-color: rgba(0,0,0,0.06); border: none; border-radius: 2px; }}"
            f"QProgressBar::chunk {{ background-color: {ThemeColors.PRIMARY}; border-radius: 2px; }}"
        )
        hbox.addWidget(self._progress)

    def set_chapter(self, name: str): self._chapter_label.setText(name)
    def set_progress(self, current: int, total: int):
        self._progress.setMaximum(total)
        self._progress.setValue(current)
        self._question_num.setText(f"第 {current} / {total} 题")
