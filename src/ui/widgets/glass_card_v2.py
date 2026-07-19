"""
文件名：glass_card_v2.py
功能说明：GlassCard V2 — Medical Glass V2 卡片组件（QWidget 原生，Header/Body/Footer 三段结构）
创建日期：2026-07-18
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QFrame,
)
from PyQt6.QtCore import Qt

from src.ui.theme import ThemeColors, ThemeFonts, ThemeDimens


class GlassCardV2(QWidget):
    """
    Medical Glass V2 卡片组件。

    结构：
        ┌──────────────────────────────────────┐
        │ [icon] title          [header_right] │  ← Header
        │        subtitle                      │
        ├──────────────────────────────────────┤
        │                                      │
        │  Body (任意 QWidget)                  │
        │                                      │
        ├──────────────────────────────────────┤
        │  Footer (预留)                        │
        └──────────────────────────────────────┘

    用法：
        card = GlassCardV2(title="章节进度", subtitle="3/6 已完成", icon="📚")
        card.setBody(some_widget)
        card.setFooter(some_widget)
    """

    def __init__(
        self,
        parent: QWidget = None,
        title: str = "",
        subtitle: str = "",
        icon: str = "",
        accentColor: str = None,
    ):
        """
        参数：
            parent: 父组件
            title: 卡片标题
            subtitle: 副标题
            icon: 图标（emoji 或文字）
            accentColor: 强调色（如 ThemeColors.PRIMARY），用于 Header 左侧色条
        """
        super().__init__(parent)
        self._accent_color = accentColor or ThemeColors.PRIMARY

        self.setObjectName("glassCardV2")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self._build_structure()

        # 设置初始内容
        if icon:
            self._icon_label.setText(icon)
        if title:
            self._title_label.setText(title)
        if subtitle:
            self._subtitle_label.setText(subtitle)

    # ═══════════════════════════════════════════════════
    # 骨架构建
    # ═══════════════════════════════════════════════════

    def _build_structure(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ── Header ─────────────────────────────────
        self._header = self._build_header()
        root.addWidget(self._header)

        # ── Header / Body 分割线 ──────────────────
        self._header_divider = QFrame()
        self._header_divider.setFrameShape(QFrame.Shape.HLine)
        self._header_divider.setFixedHeight(1)
        self._header_divider.setVisible(False)
        root.addWidget(self._header_divider)

        # ── Body ───────────────────────────────────
        self._body_container = QWidget()
        self._body_layout = QVBoxLayout(self._body_container)
        self._body_layout.setContentsMargins(0, 0, 0, 0)
        self._body_layout.setSpacing(0)
        root.addWidget(self._body_container, 1)

        # ── Body / Footer 分割线 ──────────────────
        self._footer_divider = QFrame()
        self._footer_divider.setFrameShape(QFrame.Shape.HLine)
        self._footer_divider.setFixedHeight(1)
        self._footer_divider.setVisible(False)
        root.addWidget(self._footer_divider)

        # ── Footer ─────────────────────────────────
        self._footer_container = QWidget()
        self._footer_layout = QVBoxLayout(self._footer_container)
        self._footer_layout.setContentsMargins(0, 0, 0, 0)
        self._footer_layout.setSpacing(0)
        self._footer_container.setVisible(False)
        root.addWidget(self._footer_container)

    # ── Header 子布局 ──────────────────────────────

    def _build_header(self) -> QWidget:
        """构建 Header 区域：左侧 icon+title+subtitle，右侧预留"""
        container = QWidget()
        container.setObjectName("glassCardHeader")

        row = QHBoxLayout(container)
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(0)

        # ── 左侧：icon + 文字 ──────────────────────
        left = QHBoxLayout()
        left.setSpacing(12)

        # Icon
        self._icon_label = QLabel()
        self._icon_label.setObjectName("glassCardIcon")
        self._icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left.addWidget(self._icon_label)

        # Title + Subtitle 纵向
        text_col = QVBoxLayout()
        text_col.setSpacing(2)

        self._title_label = QLabel()
        self._title_label.setObjectName("glassCardTitle")
        text_col.addWidget(self._title_label)

        self._subtitle_label = QLabel()
        self._subtitle_label.setObjectName("glassCardSubtitle")
        self._subtitle_label.setVisible(False)
        text_col.addWidget(self._subtitle_label)

        left.addLayout(text_col)
        row.addLayout(left, 1)

        # ── 右侧：预留操作区域 ──────────────────────
        self._header_right_layout = QHBoxLayout()
        self._header_right_layout.setSpacing(8)
        self._header_right_layout.setAlignment(Qt.AlignmentFlag.AlignRight)
        row.addLayout(self._header_right_layout)

        return container

    # ═══════════════════════════════════════════════════
    # Public API — Body / Footer
    # ═══════════════════════════════════════════════════

    def setBody(self, widget: QWidget):
        """设置 Body 区域的内容组件"""
        self._clear_layout(self._body_layout)
        self._body_layout.addWidget(widget)

    def bodyLayout(self) -> QVBoxLayout:
        """返回 Body 的 QVBoxLayout，外部可自由往里加组件"""
        return self._body_layout

    def setFooter(self, widget: QWidget):
        """设置 Footer 区域的内容组件"""
        self._footer_container.setVisible(True)
        self._footer_divider.setVisible(True)
        self._clear_layout(self._footer_layout)
        self._footer_layout.addWidget(widget)

    def footerLayout(self) -> QVBoxLayout:
        """返回 Footer 的 QVBoxLayout"""
        self._footer_container.setVisible(True)
        self._footer_divider.setVisible(True)
        return self._footer_layout

    # ═══════════════════════════════════════════════════
    # Public API — Header 属性
    # ═══════════════════════════════════════════════════

    def setTitle(self, text: str):
        self._title_label.setText(text)

    def title(self) -> str:
        return self._title_label.text()

    def setSubtitle(self, text: str):
        self._subtitle_label.setText(text)
        self._subtitle_label.setVisible(bool(text))

    def subtitle(self) -> str:
        return self._subtitle_label.text()

    def setIcon(self, text: str):
        self._icon_label.setText(text)

    def icon(self) -> str:
        return self._icon_label.text()

    def addHeaderWidget(self, widget: QWidget):
        """向 Header 右侧添加操作组件（按钮、标签等）"""
        self._header_right_layout.addWidget(widget)

    # ═══════════════════════════════════════════════════
    # Helper
    # ═══════════════════════════════════════════════════

    @staticmethod
    def _clear_layout(layout):
        while layout.count():
            item = layout.takeAt(0)
            w = item.widget()
            if w:
                w.deleteLater()
            elif item.layout():
                GlassCardV2._clear_layout(item.layout())


# ═══════════════════════════════════════════════════════════
# 独立运行测试
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import QApplication, QPushButton

    app = QApplication(sys.argv)

    # 浅色背景容器
    container = QWidget()
    container.setStyleSheet("background-color: #F0F4F8;")
    root_layout = QVBoxLayout(container)
    root_layout.setContentsMargins(40, 40, 40, 40)

    # ── 卡片 1：完整示例 ──
    card1 = GlassCardV2(
        title="章节进度",
        subtitle="3 / 6 已完成",
        icon="📚",
        accentColor=ThemeColors.PRIMARY,
    )

    # Body：简单文字
    body1 = QLabel("呼吸系统疾病：正确率 75%\n循环系统疾病：正确率 60%")
    body1.setStyleSheet(f"color: {ThemeColors.TEXT_SECONDARY}; font-size: {ThemeFonts.SIZE_BODY}px;")
    card1.setBody(body1)

    # Header 右侧按钮
    more_btn = QPushButton("更多 ›")
    card1.addHeaderWidget(more_btn)

    # Footer
    foot1 = QLabel("最近更新：2026-07-18")
    foot1.setStyleSheet(f"color: {ThemeColors.TEXT_HINT}; font-size: {ThemeFonts.SIZE_XS}px;")
    card1.setFooter(foot1)

    root_layout.addWidget(card1)
    root_layout.addSpacing(20)

    # ── 卡片 2：最简示例 ──
    card2 = GlassCardV2(title="今日待复习")
    body2 = QLabel("没有待复习的题目，继续保持！")
    body2.setStyleSheet(f"color: {ThemeColors.TEXT_HINT}; font-size: {ThemeFonts.SIZE_BODY}px;")
    card2.setBody(body2)

    root_layout.addWidget(card2)
    root_layout.addStretch()

    container.setWindowTitle("GlassCardV2 — 独立测试")
    container.resize(520, 400)
    container.show()

    sys.exit(app.exec())
