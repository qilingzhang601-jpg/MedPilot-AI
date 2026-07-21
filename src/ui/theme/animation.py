"""
ThemeAnimation — 动画预设常量
创建日期：2026-07-21
"""


class ThemeAnimation:
    """动画时长与缓动预设"""

    # 时长（毫秒）
    DURATION_INSTANT = 0
    DURATION_FAST = 150
    DURATION_NORMAL = 300
    DURATION_SLOW = 500
    DURATION_SLOWER = 800

    # Easing 曲线类型名（对应 QEasingCurve.Type）
    EASE_OUT = "OutCubic"
    EASE_IN = "InCubic"
    EASE_IN_OUT = "InOutCubic"
    EASE_OUT_QUAD = "OutQuad"
    EASE_IN_QUAD = "InQuad"

    # 常用动画组合
    FADE_IN = ("opacity", 0.0, 1.0, DURATION_NORMAL, "OutCubic")
    FADE_OUT = ("opacity", 1.0, 0.0, DURATION_NORMAL, "InCubic")
    SCALE_CLICK = ("scale", 1.0, 1.02, 75, "OutQuad")
