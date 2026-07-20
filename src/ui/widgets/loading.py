"""
文件名：loading.py
功能说明：Loading — 统一加载转圈组件（Small / Medium / Large）
创建日期：2026-07-20

用法：
    from src.ui.widgets.loading import Loading

    spinner = Loading.small()
    spinner = Loading.medium()
    spinner = Loading.large()

    # 控制
    spinner.start()
    spinner.stop()
"""

from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel, QVBoxLayout
from PyQt6.QtCore import Qt, QTimer, QRectF
from PyQt6.QtGui import QPainter, QPen, QColor, QPaintEvent

from src.ui.theme import ThemeColors, ThemeFonts
from src.ui.design_system import Spacing, Duration


class _Spinner(QWidget):
    """
    纯 QPainter 绘制旋转圆弧。

    不依赖任何外部资源，只用 QPainter 画弧 + QTimer 旋转。
    """

    def __init__(self, size: int, stroke: int, color: str, parent=None):
        super().__init__(parent)
        self._angle = 0
        self._size = size
        self._stroke = stroke
        self._color = QColor(color)
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._tick)
        self._timer.setInterval(40)  # ~25fps

        self.setFixedSize(size + stroke * 2, size + stroke * 2)

    def _tick(self):
        self._angle = (self._angle + 12) % 360
        self.update()

    def start(self):
        self._timer.start()

    def stop(self):
        self._timer.stop()

    def paintEvent(self, event: QPaintEvent):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        margin = self._stroke
        rect = QRectF(
            margin, margin,
            self.width() - margin * 2,
            self.height() - margin * 2,
        )

        # 背景弧（浅色）
        bg_pen = QPen(self._color)
        bg_pen.setWidth(self._stroke)
        bg_pen.setColor(QColor(0, 0, 0, 12))  # low-opacity background
        painter.setPen(bg_pen)
        painter.drawArc(rect, 0, 360 * 16)

        # 前景弧（深色，旋转）
        fg_pen = QPen(self._color)
        fg_pen.setWidth(self._stroke)
        fg_pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(fg_pen)
        painter.drawArc(rect, self._angle * 16, 90 * 16)

        painter.end()


class Loading(QWidget):
    """
    统一 Loading 组件。

    工厂方法：
        Loading.small(parent)   → 小号（20px 环）
        Loading.medium(parent)  → 中号（32px 环，含文字）
        Loading.large(parent)   → 大号（48px 环，含文字）
    """

    # ── 尺寸规格 ──────────────────────────────────────
    _SPEC = {
        "small":  {"ring": 20, "stroke": 3, "font": ThemeFonts.SIZE_XS},
        "medium": {"ring": 32, "stroke": 4, "font": ThemeFonts.SIZE_SM},
        "large":  {"ring": 48, "stroke": 5, "font": ThemeFonts.SIZE_BODY},
    }

    def __init__(self, size: str = "medium", text: str = "加载中…", parent=None):
        """
        参数：
            size: "small" / "medium" / "large"
            text: Spinner 下方文字（small 不显示文字）
            parent: 父组件
        """
        super().__init__(parent)
        spec = self._SPEC.get(size, self._SPEC["medium"])
        self._spinner = _Spinner(
            size=spec["ring"],
            stroke=spec["stroke"],
            color=ThemeColors.GRAY_400,
        )

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(Spacing.SM)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        spinner_row = QHBoxLayout()
        spinner_row.setAlignment(Qt.AlignmentFlag.AlignCenter)
        spinner_row.addWidget(self._spinner)
        layout.addLayout(spinner_row)

        self._label = QLabel(text)
        self._label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._label.setStyleSheet(
            f"color: {ThemeColors.GRAY_400};"
            f"font-size: {spec['font']}px;"
            f"background: transparent;"
        )
        if size == "small":
            self._label.hide()
        layout.addWidget(self._label)

    # ═══════════════════════════════════════════════════════
    # 工厂方法
    # ═══════════════════════════════════════════════════════

    @staticmethod
    def small(parent=None) -> "Loading":
        """小号 Spinner，不包含文字"""
        return Loading(size="small", text="", parent=parent)

    @staticmethod
    def medium(parent=None) -> "Loading":
        """中号 Spinner + 「加载中…」文字"""
        return Loading(size="medium", text="加载中…", parent=parent)

    @staticmethod
    def large(parent=None) -> "Loading":
        """大号 Spinner + 「加载中…」文字"""
        return Loading(size="large", text="加载中…", parent=parent)

    # ═══════════════════════════════════════════════════════
    # 控制
    # ═══════════════════════════════════════════════════════

    def start(self):
        """开始转动"""
        self._spinner.start()

    def stop(self):
        """停止转动"""
        self._spinner.stop()

    def setText(self, text: str):
        """更新文字"""
        self._label.setText(text)


# ═══════════════════════════════════════════════════════════
# 独立运行测试
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout

    app = QApplication(sys.argv)

    win = QWidget()
    win.setStyleSheet("background-color: #F0F4F8;")
    root = QVBoxLayout(win)
    root.setContentsMargins(40, 40, 40, 40)
    root.setSpacing(24)
    root.setAlignment(Qt.AlignmentFlag.AlignCenter)

    title = QLabel("Loading Spinners — 独立测试")
    title.setAlignment(Qt.AlignmentFlag.AlignCenter)
    title.setStyleSheet(f"font-size: 16px; font-weight: bold; color: {ThemeColors.TEXT_PRIMARY};")
    root.addWidget(title)

    small = Loading.small()
    small.start()
    root.addWidget(small)

    medium = Loading.medium()
    medium.start()
    root.addWidget(medium)

    large = Loading.large()
    large.start()
    root.addWidget(large)

    root.addStretch()

    win.setWindowTitle("Loading — 独立测试")
    win.resize(400, 400)
    win.show()

    sys.exit(app.exec())
