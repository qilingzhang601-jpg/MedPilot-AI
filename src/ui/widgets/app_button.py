"""
文件名：app_button.py
功能说明：AppButton — 统一按钮组件（primary / secondary / ghost / danger）
创建日期：2026-07-19
最后更新：2026-07-19 — 视觉升级（40px高度 / 12px圆角 / 柔和hover）
"""

from PyQt6.QtWidgets import QPushButton
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon

from src.ui.theme import ThemeColors, ThemeFonts, ThemeDimens
from src.ui.icons import AppIcons


class AppButton(QPushButton):
    """
    统一按钮组件。

    变体：
        AppButton.PRIMARY    — 主操作（蓝底白字，柔和hover）
        AppButton.SECONDARY  — 次要操作（浅灰边框，hover浅蓝底）
        AppButton.GHOST      — 幽灵按钮（透明底，hover浅灰底）
        AppButton.DANGER     — 危险操作（低饱和红底白字）

    用法：
        btn = AppButton("开始学习", variant=AppButton.PRIMARY)
        btn = AppButton("取消", variant=AppButton.GHOST)
        btn = AppButton("删除", variant=AppButton.DANGER)
        btn.setIcon(QIcon(":/icons/play.svg"))
        btn.setLoading(True)
    """

    # ── 变体常量 ──────────────────────────────────────
    PRIMARY   = "primary"
    SECONDARY = "secondary"
    GHOST     = "ghost"
    DANGER    = "danger"

    # ── 统一尺寸 ──────────────────────────────────────
    _HEIGHT        = 40
    _RADIUS        = 12
    _PADDING_H     = 24
    _FONT_SIZE     = ThemeFonts.SIZE_BODY

    # ── 变体色板 ──────────────────────────────────────
    _PALETTE = {
        PRIMARY: {
            "bg":       ThemeColors.PRIMARY,
            "text":     ThemeColors.TEXT_ON_DARK,
            "border":   ThemeColors.PRIMARY,
            "hover_bg": "#5B9FE0",     # 比 PRIMARY 亮半调，更柔和
            "hover_border": "#5B9FE0",
        },
        SECONDARY: {
            "bg":       ThemeColors.SURFACE_WHITE,
            "text":     ThemeColors.TEXT_PRIMARY,
            "border":   "rgba(0,0,0,0.08)",          # 浅灰边框
            "hover_bg": ThemeColors.PRIMARY_BG,       # 浅蓝背景 (#EBF3FB)
            "hover_border": "rgba(74,142,214,0.25)",  # 浅蓝边框
        },
        GHOST: {
            "bg":       "transparent",
            "text":     ThemeColors.TEXT_SECONDARY,
            "border":   "transparent",
            "hover_bg": "rgba(0,0,0,0.04)",           # 浅灰背景
            "hover_border": "rgba(0,0,0,0.06)",
        },
        DANGER: {
            "bg":       "#D4887A",                     # 降低饱和度
            "text":     ThemeColors.TEXT_ON_DARK,
            "border":   "#D4887A",
            "hover_bg": "#C87A6C",                     # hover 略深
            "hover_border": "#C87A6C",
        },
    }

    def __init__(
        self,
        text: str = "",
        variant: str = PRIMARY,
        parent=None,
    ):
        """
        参数：
            text: 按钮文字
            variant: 变体 (PRIMARY / SECONDARY / GHOST / DANGER)
            parent: 父组件
        """
        super().__init__(text, parent)
        self._variant = variant
        self._loading = False
        self._saved_text = text

        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedHeight(self._HEIGHT)
        self._apply_style()

    # ═══════════════════════════════════════════════════
    # 样式
    # ═══════════════════════════════════════════════════

    def _apply_style(self):
        """根据当前 variant 生成并应用内联样式表"""
        p = self._PALETTE.get(self._variant, self._PALETTE[self.PRIMARY])

        bg     = p["bg"]
        text_c = p["text"]
        border = p["border"]
        h_bg   = p["hover_bg"]
        h_bd   = p["hover_border"]

        if self._loading:
            bg     = ThemeColors.GRAY_200
            text_c = ThemeColors.GRAY_400
            border = ThemeColors.GRAY_200
            h_bg   = ThemeColors.GRAY_200
            h_bd   = ThemeColors.GRAY_200

        self.setStyleSheet(
            f"QPushButton {{"
            f"  background-color: {bg};"
            f"  color: {text_c};"
            f"  border: 1px solid {border};"
            f"  border-radius: {self._RADIUS}px;"
            f"  padding-left: {self._PADDING_H}px;"
            f"  padding-right: {self._PADDING_H}px;"
            f"  font-size: {self._FONT_SIZE}px;"
            f"  font-weight: 600;"
            f"}}"
            f"QPushButton:hover {{"
            f"  background-color: {h_bg};"
            f"  border-color: {h_bd};"
            f"}}"
            f"QPushButton:disabled {{"
            f"  background-color: {ThemeColors.GRAY_200};"
            f"  color: {ThemeColors.GRAY_400};"
            f"  border-color: {ThemeColors.GRAY_200};"
            f"}}"
        )

    # ═══════════════════════════════════════════════════
    # Public API（接口完全不变）
    # ═══════════════════════════════════════════════════

    def setVariant(self, variant: str):
        """
        切换按钮变体。

        参数：
            variant: PRIMARY / SECONDARY / GHOST / DANGER
        """
        self._variant = variant
        self._apply_style()

    def variant(self) -> str:
        """返回当前变体"""
        return self._variant

    def setLoading(self, loading: bool):
        """
        切换 Loading 状态。

        参数：
            loading: True 禁用按钮并变灰；False 恢复
        """
        self._loading = loading
        self.setEnabled(not loading)
        if loading:
            self._saved_text = self.text()
            self.setText("加载中…")
        else:
            self.setText(self._saved_text)
        self._apply_style()

    def isLoading(self) -> bool:
        """返回当前是否处于 Loading 状态"""
        return self._loading

    # setIcon() 继承自 QPushButton，直接使用即可：
    #   btn.setIcon(QIcon("path/to/icon.svg"))
    #   btn.setIconSize(QSize(18, 18))
