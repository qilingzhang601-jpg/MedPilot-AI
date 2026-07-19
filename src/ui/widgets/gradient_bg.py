"""
文件名：gradient_bg.py
功能说明：渐变背景组件 — QPainter 绘制低饱和度蓝紫对角渐变
创建日期：2026-07-17
"""

from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QLinearGradient, QColor
from PyQt6.QtCore import Qt

from src.ui.theme import ThemeColors


class GradientBackground(QWidget):
    """
    渐变背景容器。

    使用 QPainter 绘制从左上到右下的低饱和度蓝紫渐变，
    用于主内容区域的背景，营造治愈系专注氛围。
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("gradientBg")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        gradient = QLinearGradient(0, 0, self.width(), int(self.height() * 0.85))
        gradient.setColorAt(0.0, QColor(ThemeColors.BG_GRADIENT_TOP))
        gradient.setColorAt(0.45, QColor("#EDF0F7"))
        gradient.setColorAt(1.0, QColor(ThemeColors.BG_GRADIENT_BOTTOM))

        painter.fillRect(self.rect(), gradient)
        painter.end()
