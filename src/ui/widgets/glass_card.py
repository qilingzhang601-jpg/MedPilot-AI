"""
文件名：glass_card.py
功能说明：毛玻璃卡片组件 — 半透明背景 + 玻璃质感边框 + 柔和阴影
创建日期：2026-07-17
"""

from PyQt6.QtWidgets import QFrame
from PyQt6.QtGui import QColor

from src.ui.theme import ThemeDimens, create_shadow


class GlassCard(QFrame):
    """
    可复用的毛玻璃卡片。

    特性：
    - 半透明白色背景（QSS #glassCard 控制）
    - 顶部/左侧亮边 + 底部/右侧暗边 模拟玻璃质感
    - 柔和的下沉阴影（QGraphicsDropShadowEffect）
    - 悬停时背景亮度提升

    用法：
        card = GlassCard()
        layout = QVBoxLayout(card)
        layout.addWidget(...)
    """

    def __init__(self, parent=None, shadow_blur=20, shadow_offset=4, shadow_opacity=25):
        """
        参数：
            parent: 父组件
            shadow_blur: 阴影模糊半径
            shadow_offset: 阴影垂直偏移
            shadow_opacity: 阴影不透明度 (0~255)
        """
        super().__init__(parent)
        self.setObjectName("glassCard")
        self.setFrameShape(QFrame.Shape.NoFrame)

        # 应用阴影效果
        shadow = create_shadow(
            blur_radius=shadow_blur,
            offset_y=shadow_offset,
            opacity=shadow_opacity,
        )
        self.setGraphicsEffect(shadow)
