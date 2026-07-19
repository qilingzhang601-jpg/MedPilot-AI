"""
文件名：base/button.py
功能说明：BaseButton — 统一按钮组件（Primary / Secondary / Ghost / Danger / Success / AI）
创建日期：2026-07-19
"""

from PyQt6.QtWidgets import QPushButton, QHBoxLayout, QLabel
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QFont

from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts


class BaseButton(QPushButton):
    """
    统一按钮组件 — 所有按钮的单一入口。

    变体：
        BaseButton.PRIMARY    — 主操作（蓝底白字）
        BaseButton.SECONDARY  — 次要操作（白底灰字边框）
        BaseButton.GHOST      — 幽灵按钮（透明底，hover 显形）
        BaseButton.DANGER     — 危险操作（红底白字）
        BaseButton.SUCCESS    — 成功/确认（绿底白字）
        BaseButton.AI         — AI 功能（靛蓝渐变底白字）

    尺寸：
        BaseButton.SM  — 小（28px 高，12px 字）
        BaseButton.MD  — 中（36px 高，13px 字，默认）
        BaseButton.LG  — 大（44px 高，14px 字）

    用法：
        btn = BaseButton("开始学习", variant=BaseButton.PRIMARY)
        btn = BaseButton("取消", variant=BaseButton.GHOST, size=BaseButton.SM)
        btn = BaseButton("删除", variant=BaseButton.DANGER, icon="🗑")
        btn = BaseButton("AI 分析", variant=BaseButton.AI, size=BaseButton.LG)
    """

    # ── 变体常量 ──────────────────────────────────────
    PRIMARY = "primary"
    SECONDARY = "secondary"
    GHOST = "ghost"
    DANGER = "danger"
    SUCCESS = "success"
    AI = "ai"

    # ── 尺寸常量 ──────────────────────────────────────
    SM = "sm"
    MD = "md"
    LG = "lg"

    # ── 尺寸规格 ──────────────────────────────────────
    _SIZE_SPEC = {
        SM:  {"height": 28, "padding_h": 12, "font_size": ThemeFonts.SIZE_XS, "radius": 6},
        MD:  {"height": 36, "padding_h": 18, "font_size": ThemeFonts.SIZE_BODY, "radius": 8},
        LG:  {"height": 44, "padding_h": 24, "font_size": ThemeFonts.SIZE_MD, "radius": 10},
    }

    # ── 变体颜色（normal 态）──────────────────────────
    _VARIANT_COLOR = {
        PRIMARY:   {"bg": ThemeColors.PRIMARY,      "text": ThemeColors.TEXT_ON_DARK, "border": ThemeColors.PRIMARY},
        SECONDARY: {"bg": ThemeColors.SURFACE_WHITE, "text": ThemeColors.TEXT_PRIMARY, "border": "rgba(0,0,0,0.10)"},
        GHOST:     {"bg": "transparent",             "text": ThemeColors.TEXT_SECONDARY, "border": "transparent"},
        DANGER:    {"bg": ThemeColors.ERROR,         "text": ThemeColors.TEXT_ON_DARK, "border": ThemeColors.ERROR},
        SUCCESS:   {"bg": ThemeColors.SUCCESS,       "text": ThemeColors.TEXT_ON_DARK, "border": ThemeColors.SUCCESS},
        AI:        {"bg": ThemeColors.AI_INDIGO,     "text": ThemeColors.TEXT_ON_DARK, "border": ThemeColors.AI_INDIGO},
    }

    # ── 变体 hover 颜色 ───────────────────────────────
    _VARIANT_HOVER = {
        PRIMARY:   {"bg": ThemeColors.PRIMARY_HOVER, "border": ThemeColors.PRIMARY_HOVER},
        SECONDARY: {"bg": ThemeColors.GRAY_100,      "border": "rgba(0,0,0,0.15)"},
        GHOST:     {"bg": "rgba(0,0,0,0.04)",        "border": "rgba(0,0,0,0.06)"},
        DANGER:    {"bg": "#C96A5D",                  "border": "#C96A5D"},
        SUCCESS:   {"bg": "#4DAE8E",                  "border": "#4DAE8E"},
        AI:        {"bg": "#5558E0",                  "border": "#5558E0"},
    }

    def __init__(
        self,
        text: str = "",
        variant: str = PRIMARY,
        size: str = MD,
        icon: str = "",
        full_width: bool = False,
        pill: bool = False,
        parent=None,
    ):
        """
        参数：
            text: 按钮文字
            variant: 变体 (PRIMARY / SECONDARY / GHOST / DANGER / SUCCESS / AI)
            size: 尺寸 (SM / MD / LG)
            icon: 图标文字（emoji 或 Unicode 字符）
            full_width: 是否撑满父容器宽度
            pill: 是否为胶囊形（高圆角）
            parent: 父组件
        """
        super().__init__(parent)
        self._variant = variant
        self._size = size
        self._icon_text = icon
        self._full_width = full_width
        self._pill = pill
        self._loading = False
        self._saved_text = text

        self._spec = self._SIZE_SPEC.get(size, self._SIZE_SPEC[self.MD])
        self._colors = self._VARIANT_COLOR.get(variant, self._VARIANT_COLOR[self.PRIMARY])
        self._hover = self._VARIANT_HOVER.get(variant, self._VARIANT_HOVER[self.PRIMARY])

        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedHeight(self._spec["height"])

        if full_width:
            self.setMinimumWidth(0)

        self._build(text)

    # ═══════════════════════════════════════════════════════
    # 构建
    # ═══════════════════════════════════════════════════════

    def _build(self, text: str):
        """构建内部布局：icon + text 水平居中"""
        # 清空默认布局
        if self.layout():
            QHBoxLayout().deleteLater()

        inner = QHBoxLayout(self)
        inner.setContentsMargins(0, 0, 0, 0)
        inner.setSpacing(6)
        inner.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Icon
        if self._icon_text:
            self._icon_label = QLabel(self._icon_text)
            self._icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self._icon_label.setStyleSheet("background: transparent; color: inherit;")
            inner.addWidget(self._icon_label)
        else:
            self._icon_label = None

        # Text
        self._text_label = QLabel(text)
        self._text_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._text_label.setStyleSheet("background: transparent; color: inherit;")
        inner.addWidget(self._text_label)

        self._apply_style()

    # ═══════════════════════════════════════════════════════
    # 样式生成
    # ═══════════════════════════════════════════════════════

    def _make_stylesheet(self, bg, text_color, border, extra: str = "") -> str:
        """生成内联样式表"""
        radius = self._spec["radius"]
        if self._pill:
            radius = self._spec["height"] // 2

        h_pad = self._spec["padding_h"]
        font_size = self._spec["font_size"]

        rules = [
            f"QPushButton {{"
            f"  background-color: {bg};"
            f"  color: {text_color};"
            f"  border: 1px solid {border};"
            f"  border-radius: {radius}px;"
            f"  padding-left: {h_pad}px;"
            f"  padding-right: {h_pad}px;"
            f"  font-size: {font_size}px;"
            f"  font-weight: bold;"
            f"}}"
        ]

        if extra:
            rules.append(extra)

        return "\n".join(rules)

    def _apply_style(self):
        """应用当前变体 + 尺寸的完整样式"""
        if self._loading:
            bg = self._colors["bg"]
            text_color = self._colors["text"]
            border = self._colors["border"]
        else:
            bg = self._colors["bg"]
            text_color = self._colors["text"]
            border = self._colors["border"]

        normal = self._make_stylesheet(bg, text_color, border)

        hover_bg = self._hover.get("bg", bg)
        hover_border = self._hover.get("border", border)
        hover = self._make_stylesheet(
            hover_bg, text_color, hover_border,
            extra=f"QPushButton:hover {{ background-color: {hover_bg}; border-color: {hover_border}; }}"
        )

        disabled = f"""
            QPushButton:disabled {{
                background-color: {ThemeColors.GRAY_200};
                color: {ThemeColors.GRAY_400};
                border-color: {ThemeColors.GRAY_200};
            }}
        """

        self.setStyleSheet(normal + hover + disabled)

    # ═══════════════════════════════════════════════════════
    # 公开 API
    # ═══════════════════════════════════════════════════════

    def setVariant(self, variant: str):
        """切换变体"""
        self._variant = variant
        self._colors = self._VARIANT_COLOR.get(variant, self._VARIANT_COLOR[self.PRIMARY])
        self._hover = self._VARIANT_HOVER.get(variant, self._VARIANT_HOVER[self.PRIMARY])
        self._apply_style()

    def setSize(self, size: str):
        """切换尺寸"""
        self._size = size
        self._spec = self._SIZE_SPEC.get(size, self._SIZE_SPEC[self.MD])
        self.setFixedHeight(self._spec["height"])
        self._apply_style()

    def setIcon(self, icon: str):
        """设置图标文字（emoji）"""
        if self._icon_label:
            self._icon_label.setText(icon)
        elif icon:
            self._icon_text = icon
            self._build(self._saved_text)
        self._icon_text = icon

    def loading(self, loading: bool = True):
        """切换 loading 状态（禁用 + 文字变灰）"""
        self._loading = loading
        self.setEnabled(not loading)
        if loading:
            self._saved_text = self._text_label.text()
            self._text_label.setText("加载中…")
        else:
            self._text_label.setText(self._saved_text)
        self._apply_style()

    # ── 属性 ──────────────────────────────────────────

    def variant(self) -> str:
        return self._variant

    def buttonSize(self) -> str:
        return self._size

    def text(self) -> str:
        return self._text_label.text()

    def textLabel(self) -> QLabel:
        return self._text_label

    def iconLabel(self):
        return self._icon_label


# ═══════════════════════════════════════════════════════════
# 独立运行测试
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel

    app = QApplication(sys.argv)

    win = QWidget()
    win.setStyleSheet("background-color: #F0F4F8;")
    root = QVBoxLayout(win)
    root.setContentsMargins(40, 40, 40, 40)
    root.setSpacing(16)

    def section(title):
        lbl = QLabel(title)
        lbl.setStyleSheet(f"font-size: 14px; font-weight: bold; color: {ThemeColors.TEXT_PRIMARY}; margin-top: 8px;")
        root.addWidget(lbl)

    def row(*btns):
        r = QHBoxLayout()
        r.setSpacing(12)
        for b in btns:
            r.addWidget(b)
        r.addStretch()
        root.addLayout(r)

    # ── 变体展示 ──────────────────────────────────────
    section("变体（Variant）— MD 默认尺寸")

    row(
        BaseButton("主要操作", variant=BaseButton.PRIMARY),
        BaseButton("次要操作", variant=BaseButton.SECONDARY),
        BaseButton("幽灵按钮", variant=BaseButton.GHOST),
        BaseButton("危险操作", variant=BaseButton.DANGER),
        BaseButton("确认完成", variant=BaseButton.SUCCESS),
        BaseButton("AI 分析", variant=BaseButton.AI),
    )

    # ── 尺寸展示 ──────────────────────────────────────
    section("尺寸（Size）— PRIMARY 变体")

    row(
        BaseButton("小按钮", variant=BaseButton.PRIMARY, size=BaseButton.SM),
        BaseButton("中按钮", variant=BaseButton.PRIMARY, size=BaseButton.MD),
        BaseButton("大按钮", variant=BaseButton.PRIMARY, size=BaseButton.LG),
    )

    # ── 带图标 ────────────────────────────────────────
    section("图标（Icon）")

    row(
        BaseButton("开始学习", variant=BaseButton.PRIMARY, icon="▶"),
        BaseButton("保存记录", variant=BaseButton.SECONDARY, icon="💾"),
        BaseButton("删除", variant=BaseButton.DANGER, icon="🗑"),
        BaseButton("AI 建议", variant=BaseButton.AI, icon="🤖"),
    )

    # ── Pill 胶囊形 ────────────────────────────────────
    section("Pill 胶囊形")

    row(
        BaseButton("西医综合", variant=BaseButton.GHOST, pill=True, size=BaseButton.SM),
        BaseButton("考研英语", variant=BaseButton.GHOST, pill=True, size=BaseButton.SM),
        BaseButton("考研政治", variant=BaseButton.PRIMARY, pill=True, size=BaseButton.SM),
    )

    # ── 全宽 ──────────────────────────────────────────
    section("Full Width 全宽")

    full = BaseButton("开始今日学习（全宽）", variant=BaseButton.PRIMARY, size=BaseButton.LG, full_width=True, icon="🚀")
    root.addWidget(full)

    # ── Disabled 态 ───────────────────────────────────
    section("Disabled 禁用态")

    d1 = BaseButton("已提交", variant=BaseButton.SUCCESS)
    d1.setEnabled(False)
    d2 = BaseButton("不可用", variant=BaseButton.PRIMARY)
    d2.setEnabled(False)
    d3 = BaseButton("禁用的次要", variant=BaseButton.SECONDARY)
    d3.setEnabled(False)
    row(d1, d2, d3)

    root.addStretch()

    win.setWindowTitle("BaseButton — 独立测试")
    win.resize(680, 520)
    win.show()

    sys.exit(app.exec())
