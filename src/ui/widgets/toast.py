"""
文件名：toast.py
功能说明：Toast — 统一消息提示组件（Success / Warning / Error / Info）
创建日期：2026-07-20

用法：
    from src.ui.widgets.toast import Toast

    # 在父窗口上弹出 Toast
    Toast.success(parent, "操作成功！")
    Toast.warning(parent, "请注意检查输入")
    Toast.error(parent, "保存失败，请重试")
    Toast.info(parent, "正在加载数据…")

特点：
    - 右下角自动定位
    - 3 秒后自动消失
    - 淡入淡出动画
"""

import math

from PyQt6.QtWidgets import (
    QWidget, QHBoxLayout, QLabel, QGraphicsOpacityEffect,
)
from PyQt6.QtCore import (
    Qt, QTimer, QPropertyAnimation, QEasingCurve, QPoint, QRect,
)
from PyQt6.QtGui import QPaintEvent, QPainter, QPainterPath, QColor

from src.ui.theme import ThemeColors, ThemeFonts
from src.ui.design_system import Spacing, Radius, Duration, Shadow
from src.ui.icons import AppIcons


class _ToastWidget(QWidget):
    """
    单条 Toast 控件（内部使用）。

    右下角浮层，带颜色侧条 + icon + 文字 + 淡入淡出。
    """

    # ── 类型配置 ────────────────────────────────────
    _TYPE_CONFIG = {
        "success": {
            "color": ThemeColors.SUCCESS,
            "bg":    ThemeColors.SUCCESS_BG,
            "icon":  AppIcons.SUCCESS,
        },
        "warning": {
            "color": ThemeColors.WARNING,
            "bg":    ThemeColors.WARNING_LIGHT,
            "icon":  AppIcons.WARNING,
        },
        "error": {
            "color": ThemeColors.ERROR,
            "bg":    ThemeColors.ERROR_LIGHT,
            "icon":  AppIcons.ERROR,
        },
        "info": {
            "color": ThemeColors.AI_INDIGO,
            "bg":    "#EEF2FF",
            "icon":  AppIcons.INFO,
        },
    }

    TOAST_WIDTH = 340
    TOAST_HEIGHT = 52

    def __init__(
        self,
        toast_type: str,
        message: str,
        parent: QWidget,
        on_dismiss,
    ):
        super().__init__(parent)
        self._toast_type = toast_type
        self._on_dismiss = on_dismiss
        cfg = self._TYPE_CONFIG.get(toast_type, self._TYPE_CONFIG["info"])

        # ── 无边框透明背景 ──────────────────────────
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.SubWindow
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setFixedSize(self.TOAST_WIDTH, self.TOAST_HEIGHT)

        # ── 透明度效果 ──────────────────────────────
        self._opacity_effect = QGraphicsOpacityEffect(self)
        self._opacity_effect.setOpacity(0.0)
        self.setGraphicsEffect(self._opacity_effect)

        # ── 内部布局 ────────────────────────────────
        self._build(cfg, message)

        # ── 定位到右下角 ────────────────────────────
        self._position(parent)

        # ── 入场动画 ────────────────────────────────
        self._anim_in = QPropertyAnimation(self._opacity_effect, b"opacity")
        self._anim_in.setDuration(Duration.NORMAL)
        self._anim_in.setStartValue(0.0)
        self._anim_in.setEndValue(1.0)
        self._anim_in.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._anim_in.finished.connect(self._schedule_dismiss)
        self._anim_in.start()

        self.show()
        self.raise_()

    def _build(self, cfg: dict, message: str):
        """构建 UI"""
        inner = QWidget(self)
        inner.setObjectName("toastInner")
        inner.setGeometry(0, 0, self.TOAST_WIDTH, self.TOAST_HEIGHT)
        inner.setStyleSheet(
            f"QWidget#toastInner {{"
            f"  background-color: {cfg['bg']};"
            f"  border: 1px solid rgba(0,0,0,0.06);"
            f"  border-radius: {Radius.MD}px;"
            f"}}"
        )

        layout = QHBoxLayout(inner)
        layout.setContentsMargins(
            Spacing.LG, Spacing.SM, Spacing.LG, Spacing.SM
        )
        layout.setSpacing(Spacing.INLINE)

        # 颜色指示条（左侧竖线）
        bar = QWidget()
        bar.setFixedSize(4, 24)
        bar.setStyleSheet(
            f"background-color: {cfg['color']};"
            f"border-radius: 2px;"
        )
        layout.addWidget(bar)

        # 图标
        icon_label = QLabel(cfg["icon"])
        icon_label.setStyleSheet(
            f"font-size: 18px; background: transparent;"
        )
        layout.addWidget(icon_label)

        # 文字
        msg_label = QLabel(message)
        msg_label.setWordWrap(True)
        msg_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_BODY}px;"
            f"background: transparent;"
        )
        layout.addWidget(msg_label, 1)

    def _position(self, parent: QWidget):
        """定位到父窗口右下角"""
        if parent:
            parent_rect = parent.geometry()
            x = parent_rect.right() - self.TOAST_WIDTH - Spacing.XL
            y = parent_rect.bottom() - self.TOAST_HEIGHT - Spacing.XL
        else:
            x = 100
            y = 100
        self.move(x, y)

    def _schedule_dismiss(self):
        """入场动画结束后，等 3 秒再退场"""
        QTimer.singleShot(3000, self._fade_out)

    def _fade_out(self):
        """淡出动画 → 销毁"""
        self._anim_out = QPropertyAnimation(self._opacity_effect, b"opacity")
        self._anim_out.setDuration(Duration.NORMAL)
        self._anim_out.setStartValue(1.0)
        self._anim_out.setEndValue(0.0)
        self._anim_out.setEasingCurve(QEasingCurve.Type.InCubic)
        self._anim_out.finished.connect(self._dismiss)
        self._anim_out.start()

    def _dismiss(self):
        """销毁自身并通知 Toast 管理器"""
        self.hide()
        if self._on_dismiss:
            self._on_dismiss(self)


class Toast:
    """
    Toast 静态管理器。

    用法：
        Toast.success(parent, "保存成功")
        Toast.warning(parent, "请检查输入")
        Toast.error(parent, "操作失败")
        Toast.info(parent, "正在加载…")
    """

    # ── 活跃的 Toast 列表（用于堆叠偏移）─────────────
    _active: list[_ToastWidget] = []

    @classmethod
    def _on_dismiss(cls, widget: _ToastWidget):
        """Toast 消失回调"""
        if widget in cls._active:
            cls._active.remove(widget)
        widget.deleteLater()

    @classmethod
    def _show(cls, parent: QWidget, toast_type: str, message: str):
        """内部：创建并显示一个 Toast"""
        toast = _ToastWidget(
            toast_type=toast_type,
            message=message,
            parent=parent,
            on_dismiss=cls._on_dismiss,
        )

        # 堆叠偏移：每个活跃的 Toast 往上偏移
        offset_y = 0
        for existing in cls._active:
            offset_y += _ToastWidget.TOAST_HEIGHT + Spacing.SM

        pos = toast.pos()
        toast.move(pos.x(), pos.y() - offset_y)

        cls._active.append(toast)

    @staticmethod
    def success(parent: QWidget, message: str):
        """成功提示（绿色）"""
        Toast._show(parent, "success", message)

    @staticmethod
    def warning(parent: QWidget, message: str):
        """警告提示（黄色）"""
        Toast._show(parent, "warning", message)

    @staticmethod
    def error(parent: QWidget, message: str):
        """错误提示（红色）"""
        Toast._show(parent, "error", message)

    @staticmethod
    def info(parent: QWidget, message: str):
        """信息提示（蓝色）"""
        Toast._show(parent, "info", message)


# ═══════════════════════════════════════════════════════════
# 独立运行测试
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import (
        QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    )

    app = QApplication(sys.argv)

    win = QWidget()
    win.setStyleSheet("background-color: #F0F4F8;")
    win.resize(600, 500)
    root = QVBoxLayout(win)
    root.setContentsMargins(40, 40, 40, 40)
    root.setAlignment(Qt.AlignmentFlag.AlignTop)
    root.setSpacing(12)

    title = QLabel("Toast — 独立测试")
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

    make_btn("Success Toast", lambda: Toast.success(win, "操作成功！数据已保存"))
    make_btn("Warning Toast", lambda: Toast.warning(win, "请注意：考试时间还剩 5 分钟"))
    make_btn("Error Toast", lambda: Toast.error(win, "保存失败，请检查网络连接"))
    make_btn("Info Toast", lambda: Toast.info(win, "正在同步学习数据…"))
    make_btn("连续弹 4 个", lambda: (
        Toast.success(win, "保存成功"),
        Toast.info(win, "同步中…"),
        Toast.warning(win, "内存不足"),
        Toast.error(win, "网络断开"),
    ))

    root.addStretch()

    win.setWindowTitle("Toast — 独立测试")
    win.show()

    sys.exit(app.exec())
