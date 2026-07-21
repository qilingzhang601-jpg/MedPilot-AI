"""
create_shadow — 阴影工厂 + 预设
创建日期：2026-07-17
"""

from PyQt6.QtWidgets import QGraphicsDropShadowEffect
from PyQt6.QtGui import QColor


def create_shadow(blur_radius=20, offset_y=4, opacity=30):
    """
    创建 QGraphicsDropShadowEffect。

    参数：
        blur_radius: 模糊半径（默认 20）
        offset_y: 垂直偏移（默认 4）
        opacity: 阴影不透明度 0~255（默认 30）
    返回：
        QGraphicsDropShadowEffect
    """
    shadow = QGraphicsDropShadowEffect()
    shadow.setBlurRadius(blur_radius)
    shadow.setOffset(0, offset_y)
    shadow.setColor(QColor(0, 0, 0, opacity))
    return shadow


class ThemeShadow:
    """阴影预设常量"""

    CARD_BLUR = 20
    CARD_OFFSET = 4
    CARD_OPACITY = 25
    MODAL_BLUR = 36
    MODAL_OFFSET = 8
    MODAL_OPACITY = 22
    TOAST_BLUR = 16
    TOAST_OFFSET = 4
    TOAST_OPACITY = 15
