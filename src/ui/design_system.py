"""
文件名：design_system.py
功能说明：MedPilot AI Design System V1 — 间距 / 圆角 / 阴影 / 尺寸 / 动画
创建日期：2026-07-19

用法：
    from src.ui.design_system import Spacing, Radius, Shadow, Size, Duration
    from src.ui.design_system import DS  # 快捷入口
"""

from dataclasses import dataclass
from typing import Tuple

from PyQt6.QtWidgets import QGraphicsDropShadowEffect
from PyQt6.QtGui import QColor


# ═══════════════════════════════════════════════════════════
# Spacing — 全局间距
# ═══════════════════════════════════════════════════════════

class Spacing:
    """8px 基准间距系统"""

    XS   = 4
    SM   = 8
    MD   = 12
    LG   = 16
    XL   = 20
    XXL  = 24
    XXXL = 32
    HUGE = 40
    MASSIVE = 48

    # 语义别名
    INLINE      = SM     # 图标与文字间距
    ITEM        = MD     # 列表项间距
    CARD_GAP    = MD     # 卡片网格间距
    SECTION     = XL     # 区块间距
    PAGE        = XXL    # 页面边距
    CARD_PAD    = XL     # 卡片内边距


# ═══════════════════════════════════════════════════════════
# Radius — 全局圆角
# ═══════════════════════════════════════════════════════════

class Radius:
    """圆角系统"""

    SM  = 8     # 标签 / 徽章 / 小按钮
    MD  = 12    # 按钮 / 输入框
    LG  = 16    # 卡片
    XL  = 20    # 大卡片 / 弹窗

    # 语义别名
    BUTTON  = MD
    CARD    = LG
    INPUT   = MD
    TAG     = SM
    MODAL   = XL
    PILL    = 999  # 胶囊形（半高圆角）


# ═══════════════════════════════════════════════════════════
# Shadow — 全局阴影
# ═══════════════════════════════════════════════════════════

@dataclass(frozen=True)
class ShadowPreset:
    blur: int
    offset_y: int
    opacity: int


class Shadow:
    """阴影预设"""

    SMALL  = ShadowPreset(blur=8,  offset_y=2, opacity=10)
    MEDIUM = ShadowPreset(blur=20, offset_y=4, opacity=15)
    LARGE  = ShadowPreset(blur=36, offset_y=8, opacity=22)

    @staticmethod
    def create(preset: ShadowPreset) -> QGraphicsDropShadowEffect:
        """从预设创建 QGraphicsDropShadowEffect"""
        effect = QGraphicsDropShadowEffect()
        effect.setBlurRadius(preset.blur)
        effect.setOffset(0, preset.offset_y)
        effect.setColor(QColor(15, 23, 42, preset.opacity))  # GRAY_900
        return effect

    @staticmethod
    def custom(blur: int = 20, offset_y: int = 4, opacity: int = 30) -> QGraphicsDropShadowEffect:
        """创建自定义阴影"""
        effect = QGraphicsDropShadowEffect()
        effect.setBlurRadius(blur)
        effect.setOffset(0, offset_y)
        effect.setColor(QColor(0, 0, 0, opacity))
        return effect


# ═══════════════════════════════════════════════════════════
# Size — 全局尺寸
# ═══════════════════════════════════════════════════════════

class Size:
    """组件尺寸"""

    # ── 页面 ──
    PAGE_MAX_WIDTH    = 1200
    SIDEBAR_WIDTH     = 220
    HEADER_HEIGHT     = 56

    # ── 按钮高度 ──
    BUTTON_SM  = 28
    BUTTON_MD  = 36
    BUTTON_LG  = 44

    # ── 图标尺寸 ──
    ICON_SM  = 16
    ICON_MD  = 20
    ICON_LG  = 24
    ICON_XL  = 32

    # ── 输入框 ──
    INPUT_HEIGHT  = 40

    # ── 导航 ──
    NAV_ITEM_HEIGHT = 48

    # ── 图表 ──
    DONUT_SM  = 64
    DONUT_MD  = 76
    DONUT_LG  = 90
    DONUT_XL  = 120


# ═══════════════════════════════════════════════════════════
# Duration — 动画时长
# ═══════════════════════════════════════════════════════════

class Duration:
    """动画时长（毫秒）"""

    INSTANT = 0
    FAST    = 150
    NORMAL  = 300
    SLOW    = 500
    SLOWER  = 800


# ═══════════════════════════════════════════════════════════
# DS — 聚合入口
# ═══════════════════════════════════════════════════════════

class DS:
    """Design System 聚合入口

    用法：
        DS.spacing.PAGE      → 24
        DS.radius.CARD       → 16
        DS.shadow.MEDIUM     → ShadowPreset(blur=20, ...)
        DS.size.BUTTON_MD    → 36
        DS.duration.FAST     → 150
    """

    spacing  = Spacing
    radius   = Radius
    shadow   = Shadow
    size     = Size
    duration = Duration
