"""
OptionButton — 单个答题选项按钮（5 状态 + 缩放动画 + 前导图标）
创建日期：2026-07-20
"""

from PyQt6.QtWidgets import QPushButton
from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QRect

from src.ui.theme import ThemeColors, ThemeFonts
from src.ui.design_system import Radius


class OptionButton(QPushButton):
    """答题选项按钮 — 包含 5 种视觉状态和点击缩放动画"""

    DEFAULT           = "default"
    SELECTED_CORRECT  = "selected_correct"
    SELECTED_WRONG    = "selected_wrong"
    REVEAL_CORRECT    = "reveal_correct"
    DIMMED            = "dimmed"

    def __init__(self, letter: str, parent=None):
        super().__init__(parent)
        self._letter = letter
        self._state = self.DEFAULT
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMinimumHeight(54)
        self.setStyleSheet(self._build_style(self.DEFAULT))

    @property
    def letter(self): return self._letter

    @property
    def state(self): return self._state

    # ── Style ──────────────────────────────────────────

    def _build_style(self, state: str) -> str:
        base = (
            "QPushButton { text-align: left; padding: 14px 18px;"
            f"font-size: {ThemeFonts.SIZE_BODY}px;"
            f"border-radius: {Radius.MD}px; border: 1.5px solid;"
        )
        if state == self.DEFAULT:
            base += (
                "background-color: rgba(255,255,255,0.65);"
                "border-color: rgba(0,0,0,0.06);"
                f"color: {ThemeColors.TEXT_PRIMARY};"
                "}"
                "QPushButton:hover {"
                "  background-color: rgba(255,255,255,0.88);"
                f" border-color: {ThemeColors.PRIMARY}66;"
                "}"
            )
        elif state == self.SELECTED_CORRECT:
            base += (
                f"background-color: {ThemeColors.SUCCESS_BG};"
                f"border-color: {ThemeColors.SUCCESS};"
                f"color: {ThemeColors.TEXT_PRIMARY}; font-weight: bold;"
                "}"
            )
        elif state == self.SELECTED_WRONG:
            base += (
                f"background-color: {ThemeColors.ERROR_LIGHT};"
                f"border-color: {ThemeColors.ERROR};"
                f"color: {ThemeColors.TEXT_PRIMARY}; font-weight: bold;"
                "}"
            )
        elif state == self.REVEAL_CORRECT:
            base += (
                f"background-color: {ThemeColors.SUCCESS_BG};"
                f"border-color: {ThemeColors.SUCCESS};"
                f"color: {ThemeColors.TEXT_PRIMARY};"
                "}"
            )
        elif state == self.DIMMED:
            base += (
                "background-color: rgba(255,255,255,0.30);"
                "border-color: rgba(0,0,0,0.03);"
                f"color: {ThemeColors.GRAY_400};"
                "}"
            )
        return base

    # ── Public API ─────────────────────────────────────

    def set_state(self, state: str, icon_prefix: str = ""):
        self._state = state
        self.setStyleSheet(self._build_style(state))
        if icon_prefix:
            self.setText(f"  {icon_prefix}{self._letter}.  {self._option_text}")
        self.setEnabled(False)
        self.setCursor(Qt.CursorShape.ArrowCursor)

    def set_option_text(self, text: str):
        self._option_text = text
        self.setText(f"  {self._letter}.  {text}")

    def animate_scale(self):
        """150ms 1.0→1.02→1.0"""
        geo = self.geometry()
        expanded = QRect(geo.x()-1, geo.y()-1, geo.width()+2, geo.height()+2)
        a1 = QPropertyAnimation(self, b"geometry")
        a1.setDuration(75); a1.setStartValue(geo); a1.setEndValue(expanded)
        a1.setEasingCurve(QEasingCurve.Type.OutQuad)
        a2 = QPropertyAnimation(self, b"geometry")
        a2.setDuration(75); a2.setStartValue(expanded); a2.setEndValue(geo)
        a2.setEasingCurve(QEasingCurve.Type.InQuad)
        a1.finished.connect(a2.start)
        a1.start()
