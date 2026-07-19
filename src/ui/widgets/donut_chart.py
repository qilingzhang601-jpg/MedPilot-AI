"""
文件名：donut_chart.py
功能说明：环形进度图表 — QPainter 绘制环形进度条 + 中心文字
创建日期：2026-07-17
"""

from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QPen, QColor, QFont
from PyQt6.QtCore import Qt, QRectF

from src.ui.theme import ThemeColors, ThemeFonts


class DonutChart(QWidget):
    """
    环形进度图表。

    绘制一个背景圆环（灰色）+ 前景进度弧（彩色）+ 中心百分比文字。

    用法：
        donut = DonutChart(value=0.75, color=ThemeColors.SUCCESS, size=80)
        donut.set_value(0.85)  # 动态更新进度
    """

    def __init__(self, value=0.0, color=None, bg_color=None,
                 size=76, ring_width=7, font_size=None, parent=None):
        """
        参数：
            value: 初始进度值 (0.0 ~ 1.0)
            color: 前景弧颜色（默认主色调）
            bg_color: 背景环颜色（默认浅灰）
            size: 组件尺寸 (px)
            ring_width: 环宽度 (px)
            font_size: 中心文字字号（默认 14）
            parent: 父组件
        """
        super().__init__(parent)
        self._value = max(0.0, min(1.0, value))
        self._color = color or ThemeColors.PRIMARY
        self._bg_color = bg_color or "rgba(0,0,0,0.06)"
        self._ring_width = ring_width
        self._font_size = font_size or ThemeFonts.SIZE_MD
        self.setFixedSize(size, size)

    def set_value(self, value: float):
        """更新进度值并重绘。"""
        self._value = max(0.0, min(1.0, value))
        self.update()

    def value(self) -> float:
        return self._value

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        w = self.width()
        h = self.height()
        margin = self._ring_width + 2
        rect = QRectF(margin, margin, w - 2 * margin, h - 2 * margin)

        # ── 背景环 ──
        pen_bg = QPen(QColor(self._bg_color), self._ring_width)
        pen_bg.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(pen_bg)
        painter.drawArc(rect, 0, 360 * 16)

        # ── 前景进度弧 ──
        if self._value > 0:
            pen_fg = QPen(QColor(self._color), self._ring_width)
            pen_fg.setCapStyle(Qt.PenCapStyle.RoundCap)
            painter.setPen(pen_fg)
            # QPainter 角度单位为 1/16 度，从 3 点钟方向逆时针
            span_angle = int(self._value * 360 * 16)
            painter.drawArc(rect, 90 * 16, -span_angle)

        # ── 中心文字 ──
        font = QFont(ThemeFonts.FAMILY.split(",")[0].strip('"'), self._font_size)
        font.setBold(True)
        painter.setFont(font)
        painter.setPen(QColor(ThemeColors.TEXT_PRIMARY))
        text = f"{int(self._value * 100)}%"
        painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, text)

        painter.end()
