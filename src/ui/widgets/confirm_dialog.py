"""
文件名：confirm_dialog.py
功能说明：ConfirmDialog — 统一确认对话框（Normal / Danger 两种模式）
创建日期：2026-07-20

用法：
    from src.ui.widgets.confirm_dialog import ConfirmDialog

    # Normal 模式
    result = ConfirmDialog.show(
        parent=window,
        title="确认退出",
        message="是否退出当前答题？进度将会丢失。",
    )

    # Danger 模式
    result = ConfirmDialog.show(
        parent=window,
        title="删除记录",
        message="删除后无法恢复，确认删除吗？",
        mode="danger",
        confirm_text="删除",
    )

    # result: True = 确认, False = 取消
"""

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QWidget, QGraphicsOpacityEffect,
)
from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QRect, QPoint
from PyQt6.QtGui import QColor, QPainter, QPaintEvent, QPainterPath

from src.ui.theme import ThemeColors, ThemeFonts
from src.ui.design_system import Spacing, Radius, Duration, Shadow
from src.ui.icons import AppIcons


class _Overlay(QWidget):
    """
    半透明遮罩层。
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.SubWindow
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)

        if parent:
            self.setGeometry(parent.rect())

        self._opacity = QGraphicsOpacityEffect(self)
        self._opacity.setOpacity(0.0)
        self.setGraphicsEffect(self._opacity)

        self._anim = QPropertyAnimation(self._opacity, b"opacity")
        self._anim.setDuration(Duration.FAST)
        self._anim.setStartValue(0.0)
        self._anim.setEndValue(1.0)
        self._anim.setEasingCurve(QEasingCurve.Type.OutCubic)

    def showEvent(self, event):
        super().showEvent(event)
        self._anim.start()

    def paintEvent(self, event: QPaintEvent):
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor(0, 0, 0, 80))
        painter.end()


class _ConfirmDialog(QDialog):
    """
    确认对话框（内部实现）。
    """

    DIALOG_WIDTH = 400
    DIALOG_MIN_HEIGHT = 200

    def __init__(
        self,
        parent,
        title: str,
        message: str,
        mode: str,
        confirm_text: str,
        cancel_text: str,
    ):
        super().__init__(parent)
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.Dialog
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setModal(True)
        self.setFixedWidth(self.DIALOG_WIDTH)

        self._mode = mode
        self._result = False

        self._build(title, message, confirm_text, cancel_text)
        self._center(parent)

    def _build(
        self,
        title: str,
        message: str,
        confirm_text: str,
        cancel_text: str,
    ):
        """构建对话框 UI"""
        # ── 根布局（带 padding 做阴影留白）──────────
        outer = QVBoxLayout(self)
        outer.setContentsMargins(
            Spacing.XS, Spacing.XS, Spacing.XS, Spacing.XS
        )
        outer.setSpacing(0)

        # ── 白色卡片 ─────────────────────────────────
        self._card = QWidget()
        self._card.setObjectName("confirmCard")
        self._card.setStyleSheet(
            f"QWidget#confirmCard {{"
            f"  background-color: {ThemeColors.SURFACE_WHITE};"
            f"  border: 1px solid rgba(0,0,0,0.06);"
            f"  border-radius: {Radius.XL}px;"
            f"}}"
        )

        card_layout = QVBoxLayout(self._card)
        card_layout.setContentsMargins(
            Spacing.XXL, Spacing.XXL, Spacing.XXL, Spacing.LG
        )
        card_layout.setSpacing(Spacing.MD)

        # ── 标题行 (icon + title + close) ───────────
        header = QHBoxLayout()
        header.setSpacing(Spacing.INLINE)

        icon_map = {
            "normal": AppIcons.QUESTION,
            "danger": AppIcons.WARNING,
        }
        mode_icon = icon_map.get(self._mode, AppIcons.QUESTION)

        icon_lbl = QLabel(mode_icon)
        icon_lbl.setStyleSheet(
            f"font-size: 22px; background: transparent;"
        )
        header.addWidget(icon_lbl)

        title_lbl = QLabel(title)
        title_lbl.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_LG}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        header.addWidget(title_lbl, 1)

        card_layout.addLayout(header)

        # ── 消息正文 ─────────────────────────────────
        msg_lbl = QLabel(message)
        msg_lbl.setWordWrap(True)
        msg_lbl.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_BODY}px;"
            f"background: transparent;"
            f"line-height: 1.6;"
        )
        card_layout.addWidget(msg_lbl)

        card_layout.addSpacing(Spacing.SM)

        # ── 按钮行 ───────────────────────────────────
        btn_row = QHBoxLayout()
        btn_row.setSpacing(Spacing.SM)
        btn_row.addStretch()

        # 取消按钮
        cancel_btn = QPushButton(cancel_text)
        cancel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel_btn.setFixedHeight(40)
        cancel_btn.setFixedWidth(88)
        cancel_btn.setStyleSheet(
            f"QPushButton {{"
            f"  background-color: {ThemeColors.GRAY_100};"
            f"  color: {ThemeColors.TEXT_SECONDARY};"
            f"  border: 1px solid rgba(0,0,0,0.06);"
            f"  border-radius: {Radius.MD}px;"
            f"  font-size: {ThemeFonts.SIZE_BODY}px;"
            f"  font-weight: 600;"
            f"}}"
            f"QPushButton:hover {{"
            f"  background-color: {ThemeColors.GRAY_200};"
            f"}}"
        )
        cancel_btn.clicked.connect(self._on_cancel)
        btn_row.addWidget(cancel_btn)

        # 确认按钮
        is_danger = self._mode == "danger"
        confirm_bg = ThemeColors.ERROR if is_danger else ThemeColors.PRIMARY
        confirm_hover = "#C96A5D" if is_danger else ThemeColors.PRIMARY_HOVER

        confirm_btn = QPushButton(confirm_text)
        confirm_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        confirm_btn.setFixedHeight(40)
        confirm_btn.setMinimumWidth(88)
        confirm_btn.setStyleSheet(
            f"QPushButton {{"
            f"  background-color: {confirm_bg};"
            f"  color: {ThemeColors.TEXT_ON_DARK};"
            f"  border: 1px solid {confirm_bg};"
            f"  border-radius: {Radius.MD}px;"
            f"  padding-left: 20px;"
            f"  padding-right: 20px;"
            f"  font-size: {ThemeFonts.SIZE_BODY}px;"
            f"  font-weight: bold;"
            f"}}"
            f"QPushButton:hover {{"
            f"  background-color: {confirm_hover};"
            f"  border-color: {confirm_hover};"
            f"}}"
        )
        confirm_btn.clicked.connect(self._on_confirm)
        btn_row.addWidget(confirm_btn)

        card_layout.addLayout(btn_row)

        outer.addWidget(self._card)
        self.adjustSize()

    def _center(self, parent):
        """居中于父窗口"""
        if parent:
            parent_rect = parent.geometry()
            x = parent_rect.x() + (parent_rect.width() - self.width()) // 2
            y = parent_rect.y() + (parent_rect.height() - self.height()) // 2
            self.move(x, y)

    def _on_confirm(self):
        self._result = True
        self.accept()

    def _on_cancel(self):
        self._result = False
        self.reject()

    def result(self) -> bool:
        return self._result


class ConfirmDialog:
    """
    统一确认对话框。

    Normal 模式：蓝色确认按钮
    Danger 模式：红色确认按钮

    用法：
        # Normal
        ok = ConfirmDialog.show(parent=win, title="确认退出", message="...")
        if ok:
            ...

        # Danger
        ok = ConfirmDialog.show(
            parent=win,
            title="删除记录",
            message="此操作不可撤销",
            mode="danger",
            confirm_text="删除",
        )
    """

    @staticmethod
    def show(
        parent,
        title: str,
        message: str,
        mode: str = "normal",
        confirm_text: str = "确定",
        cancel_text: str = "取消",
    ) -> bool:
        """
        显示确认对话框。

        参数：
            parent: 父窗口
            title: 对话框标题
            message: 提示文字
            mode: "normal" | "danger"
            confirm_text: 确认按钮文字
            cancel_text: 取消按钮文字
        返回：
            bool: True = 确认, False = 取消
        """
        # 遮罩
        overlay = _Overlay(parent)
        overlay.show()

        # 对话框
        dlg = _ConfirmDialog(
            parent=parent,
            title=title,
            message=message,
            mode=mode,
            confirm_text=confirm_text,
            cancel_text=cancel_text,
        )

        dlg.exec()

        overlay.close()
        return dlg.result()


# ═══════════════════════════════════════════════════════════
# 独立运行测试
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QPushButton, QLabel,
    )

    app = QApplication(sys.argv)

    win = QWidget()
    win.setStyleSheet("background-color: #F0F4F8;")
    win.resize(500, 400)
    root = QVBoxLayout(win)
    root.setContentsMargins(40, 40, 40, 40)
    root.setAlignment(Qt.AlignmentFlag.AlignTop)
    root.setSpacing(12)

    title = QLabel("ConfirmDialog — 独立测试")
    title.setStyleSheet(
        f"font-size: 16px; font-weight: bold; color: {ThemeColors.TEXT_PRIMARY};"
    )
    root.addWidget(title)

    def make_btn(label, callback):
        btn = QPushButton(label)
        btn.setFixedHeight(40)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.setStyleSheet(
            f"QPushButton {{ background: {ThemeColors.SURFACE_WHITE};"
            f"border: 1px solid rgba(0,0,0,0.10); border-radius: 8px;"
            f"padding: 0 20px; font-size: {ThemeFonts.SIZE_BODY}px; }}"
            f"QPushButton:hover {{ background: {ThemeColors.GRAY_100}; }}"
        )
        btn.clicked.connect(callback)
        root.addWidget(btn)

    def test_normal():
        ok = ConfirmDialog.show(
            parent=win,
            title="确认退出",
            message="是否退出当前答题？进度将会丢失。",
            mode="normal",
        )
        if ok:
            Toast.success(win, "已确认") if "Toast" in dir() else print("确认")

    def test_danger():
        ok = ConfirmDialog.show(
            parent=win,
            title="删除记录",
            message="删除后无法恢复，确认删除吗？",
            mode="danger",
            confirm_text="删除",
        )
        if ok:
            print("已确认删除")

    make_btn("Normal 对话框", test_normal)
    make_btn("Danger 对话框", test_danger)

    root.addStretch()

    win.setWindowTitle("ConfirmDialog — 独立测试")
    win.show()

    sys.exit(app.exec())
