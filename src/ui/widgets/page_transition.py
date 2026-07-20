"""
文件名：page_transition.py
功能说明：PageTransition — 统一页面切换动画（Fade In / Fade Out / Slide Left / Slide Right）
创建日期：2026-07-20

用法：
    from src.ui.widgets.page_transition import PageTransition

    # 在 MainWindow 中初始化
    self._transition = PageTransition(self._stack)

    # 切换页面（带动画）
    self._transition.fade_to(2)           # 淡入淡出
    self._transition.slide_left_to(3)     # 从右滑入（前进感）
    self._transition.slide_right_to(0)    # 从左滑入（后退感）
"""

from PyQt6.QtWidgets import QWidget, QStackedWidget, QLabel, QGraphicsOpacityEffect
from PyQt6.QtCore import (
    Qt, QPropertyAnimation, QEasingCurve, QRect, QPoint, QParallelAnimationGroup,
)
from PyQt6.QtGui import QPixmap, QPainter

from src.ui.design_system import Duration


class PageTransition(QWidget):
    """
    页面切换动画管理器。

    绑定到一个 QStackedWidget，提供 fade / slide 切换动画。

    原理：
        1. 截取当前页面截图
        2. 在 QStackedWidget 上方放置一个半透明 overlay 显示截图
        3. 切换 QStackedWidget 索引
        4. 对 overlay 执行动画（淡出 / 滑出）
        5. 动画结束后移除 overlay
    """

    def __init__(self, stack: QStackedWidget):
        """
        参数：
            stack: 需要添加过渡动画的 QStackedWidget
        """
        super().__init__(stack)
        self._stack = stack
        self._animating = False

        # 设为 stack 的子控件，尺寸跟随
        self.setParent(stack)
        self.setGeometry(stack.rect())
        self.hide()

        # 截图标签
        self._screenshot_label = QLabel(self)
        self._screenshot_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._screenshot_label.setStyleSheet("background: transparent;")

        # 透明度（用于 fade）
        self._opacity = QGraphicsOpacityEffect(self)
        self._opacity.setOpacity(1.0)
        self.setGraphicsEffect(self._opacity)

        # 跟随 stack 大小变化
        stack.installEventFilter(self)

    # ═══════════════════════════════════════════════════════
    # 截图 + 遮罩
    # ═══════════════════════════════════════════════════════

    def _capture_current(self):
        """截取当前 stack 页面为截图"""
        current_widget = self._stack.currentWidget()
        if current_widget is None:
            return

        pixmap = current_widget.grab()
        self._screenshot_label.setPixmap(pixmap)
        self._screenshot_label.setGeometry(self._stack.rect())

    def _show_overlay(self):
        """显示截图遮罩"""
        self.setGeometry(self._stack.rect())
        self._screenshot_label.setGeometry(self._stack.rect())
        self._opacity.setOpacity(1.0)
        self.show()
        self.raise_()

    def _cleanup(self):
        """动画结束，清理遮罩"""
        self.hide()
        self._screenshot_label.clear()
        self._animating = False

    # ═══════════════════════════════════════════════════════
    # Fade 过渡
    # ═══════════════════════════════════════════════════════

    def fade_to(self, index: int, duration_ms: int = Duration.NORMAL):
        """
        淡入淡出切换到指定页面。

        参数：
            index: 目标页面索引
            duration_ms: 动画时长（毫秒）
        """
        if self._animating or index == self._stack.currentIndex():
            self._stack.setCurrentIndex(index)
            return

        self._animating = True
        self._capture_current()
        self._show_overlay()

        # 切换底层页面
        self._stack.setCurrentIndex(index)

        # 淡出截图 → 露出新页面
        anim = QPropertyAnimation(self._opacity, b"opacity")
        anim.setDuration(duration_ms)
        anim.setStartValue(1.0)
        anim.setEndValue(0.0)
        anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        anim.finished.connect(self._cleanup)
        anim.start()
        self._active_anim = anim

    # ═══════════════════════════════════════════════════════
    # Slide Left（从右侧滑入 — 前进感）
    # ═══════════════════════════════════════════════════════

    def slide_left_to(self, index: int, duration_ms: int = Duration.NORMAL):
        """
        向左滑动切换到指定页面（新页面从右侧进入）。

        参数：
            index: 目标页面索引
            duration_ms: 动画时长（毫秒）
        """
        if self._animating or index == self._stack.currentIndex():
            self._stack.setCurrentIndex(index)
            return

        self._animating = True
        stack_w = self._stack.width()
        self._capture_current()
        self._show_overlay()

        # 切换底层页面
        self._stack.setCurrentIndex(index)

        # 截图从居中向左滑出，同时淡出
        self._screenshot_label.setGeometry(0, 0, stack_w, self._stack.height())

        pos_anim = QPropertyAnimation(self._screenshot_label, b"geometry")
        pos_anim.setDuration(duration_ms)
        pos_anim.setStartValue(QRect(0, 0, stack_w, self._stack.height()))
        pos_anim.setEndValue(QRect(-stack_w // 3, 0, stack_w, self._stack.height()))
        pos_anim.setEasingCurve(QEasingCurve.Type.InOutCubic)

        fade_anim = QPropertyAnimation(self._opacity, b"opacity")
        fade_anim.setDuration(duration_ms)
        fade_anim.setStartValue(1.0)
        fade_anim.setEndValue(0.0)
        fade_anim.setEasingCurve(QEasingCurve.Type.InCubic)

        group = QParallelAnimationGroup()
        group.addAnimation(pos_anim)
        group.addAnimation(fade_anim)
        group.finished.connect(self._cleanup)
        group.start()
        self._active_anim = group

    # ═══════════════════════════════════════════════════════
    # Slide Right（从左侧滑入 — 后退感）
    # ═══════════════════════════════════════════════════════

    def slide_right_to(self, index: int, duration_ms: int = Duration.NORMAL):
        """
        向右滑动切换到指定页面（新页面从左侧进入）。

        参数：
            index: 目标页面索引
            duration_ms: 动画时长（毫秒）
        """
        if self._animating or index == self._stack.currentIndex():
            self._stack.setCurrentIndex(index)
            return

        self._animating = True
        stack_w = self._stack.width()
        self._capture_current()
        self._show_overlay()

        # 切换底层页面
        self._stack.setCurrentIndex(index)

        # 截图从居中向右滑出，同时淡出
        self._screenshot_label.setGeometry(0, 0, stack_w, self._stack.height())

        pos_anim = QPropertyAnimation(self._screenshot_label, b"geometry")
        pos_anim.setDuration(duration_ms)
        pos_anim.setStartValue(QRect(0, 0, stack_w, self._stack.height()))
        pos_anim.setEndValue(QRect(stack_w // 3, 0, stack_w, self._stack.height()))
        pos_anim.setEasingCurve(QEasingCurve.Type.InOutCubic)

        fade_anim = QPropertyAnimation(self._opacity, b"opacity")
        fade_anim.setDuration(duration_ms)
        fade_anim.setStartValue(1.0)
        fade_anim.setEndValue(0.0)
        fade_anim.setEasingCurve(QEasingCurve.Type.InCubic)

        group = QParallelAnimationGroup()
        group.addAnimation(pos_anim)
        group.addAnimation(fade_anim)
        group.finished.connect(self._cleanup)
        group.start()
        self._active_anim = group

    # ═══════════════════════════════════════════════════════
    # 事件过滤器 — 跟随 stack 大小变化
    # ═══════════════════════════════════════════════════════

    def eventFilter(self, obj, event):
        from PyQt6.QtCore import QEvent
        if obj == self._stack and event.type() == QEvent.Type.Resize:
            self.setGeometry(self._stack.rect())
        return super().eventFilter(obj, event)

    # ═══════════════════════════════════════════════════════
    # 公开属性
    # ═══════════════════════════════════════════════════════

    @property
    def is_animating(self) -> bool:
        """是否正在执行动画"""
        return self._animating


# ═══════════════════════════════════════════════════════════
# 独立运行测试
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import (
        QApplication, QMainWindow, QWidget, QVBoxLayout,
        QHBoxLayout, QPushButton, QLabel,
    )
    from PyQt6.QtCore import Qt

    from src.ui.theme import ThemeColors, ThemeFonts

    app = QApplication(sys.argv)

    # ── 模拟 MainWindow ─────────────────────────────
    class TestWindow(QMainWindow):
        def __init__(self):
            super().__init__()
            self.setWindowTitle("PageTransition — 独立测试")
            self.resize(600, 400)
            self.setStyleSheet("background-color: #F0F4F8;")

            central = QWidget()
            self.setCentralWidget(central)
            root = QVBoxLayout(central)
            root.setContentsMargins(20, 20, 20, 20)
            root.setSpacing(12)

            # 按钮栏
            btn_row = QHBoxLayout()
            btn_row.setSpacing(8)

            def make_btn(label, callback):
                btn = QPushButton(label)
                btn.setFixedHeight(36)
                btn.setCursor(Qt.CursorShape.PointingHandCursor)
                btn.setStyleSheet(
                    f"QPushButton {{ background: {ThemeColors.SURFACE_WHITE};"
                    f"border: 1px solid rgba(0,0,0,0.10); border-radius: 8px;"
                    f"padding: 0 16px; font-size: {ThemeFonts.SIZE_SM}px; }}"
                    f"QPushButton:hover {{ background: {ThemeColors.GRAY_100}; }}"
                )
                btn.clicked.connect(callback)
                return btn

            for i in range(3):
                btn_row.addWidget(make_btn(
                    f"Fade → Page {i}",
                    lambda _, idx=i: self._transition.fade_to(idx)
                ))
            btn_row.addWidget(make_btn(
                "Slide Left →",
                lambda: self._transition.slide_left_to(
                    (self._stack.currentIndex() + 1) % 3
                )
            ))
            btn_row.addWidget(make_btn(
                "← Slide Right",
                lambda: self._transition.slide_right_to(
                    (self._stack.currentIndex() - 1) % 3
                )
            ))
            btn_row.addStretch()
            root.addLayout(btn_row)

            # 页面栈
            self._stack = QStackedWidget()
            self._stack.setStyleSheet(
                f"QStackedWidget {{ background: {ThemeColors.SURFACE_WHITE};"
                f"border-radius: 16px; }}"
            )

            colors = ["#EBF3FB", "#EEF9F5", "#FBF3DB"]
            labels = ["📘 Page A", "📗 Page B", "📙 Page C"]
            for i in range(3):
                page = QWidget()
                page.setStyleSheet(f"background-color: {colors[i]}; border-radius: 16px;")
                page_layout = QVBoxLayout(page)
                page_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
                lbl = QLabel(labels[i])
                lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
                lbl.setStyleSheet(
                    f"font-size: 32px; font-weight: bold;"
                    f"color: {ThemeColors.TEXT_PRIMARY};"
                    f"background: transparent;"
                )
                page_layout.addWidget(lbl)
                self._stack.addWidget(page)

            self._stack.setCurrentIndex(0)
            root.addWidget(self._stack, 1)

            # 过渡管理器
            self._transition = PageTransition(self._stack)

    win = TestWindow()
    win.show()
    sys.exit(app.exec())
