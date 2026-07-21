"""
TimerWidget — 倒计时组件（复用 Theme + AppIcons）
创建日期：2026-07-21
"""

from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel
from PyQt6.QtCore import Qt, QTimer, pyqtSignal

from src.ui.theme import ThemeColors, ThemeFonts
from src.ui.icons import AppIcons


class TimerWidget(QWidget):
    """倒计时 MM:SS — 最后 5 分钟变红"""

    time_up = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("background: transparent;")
        self._remaining = 0; self._warning = False
        hbox = QHBoxLayout(self); hbox.setContentsMargins(0, 0, 0, 0); hbox.setSpacing(6)
        hbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon = QLabel(AppIcons.TIME); icon.setStyleSheet("font-size: 18px; background: transparent;"); hbox.addWidget(icon)
        self._label = QLabel("--:--")
        self._label.setStyleSheet(f"color: {ThemeColors.PRIMARY}; font-size: {ThemeFonts.SIZE_XXL}px; font-weight: bold; background: transparent;")
        hbox.addWidget(self._label)
        self._qtimer = QTimer(self); self._qtimer.timeout.connect(self._tick)

    def start(self, total_seconds: int):
        self._remaining = total_seconds; self._warning = False; self._update(); self._qtimer.start(1000)

    def stop(self): self._qtimer.stop()
    def remaining(self) -> int: return self._remaining

    def _tick(self):
        self._remaining -= 1; self._update()
        if self._remaining <= 0: self._qtimer.stop(); self.time_up.emit()

    def _update(self):
        m, s = divmod(max(0, self._remaining), 60)
        self._label.setText(f"{m:02d}:{s:02d}")
        c = ThemeColors.ERROR if self._remaining <= 300 else ThemeColors.PRIMARY
        self._label.setStyleSheet(f"color: {c}; font-size: {ThemeFonts.SIZE_XXL}px; font-weight: bold; background: transparent;")
