"""
文件名：base/card.py
功能说明：BaseCard — 所有卡片的抽象基座（Header / Body / Footer 三段结构）
创建日期：2026-07-18
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QFrame,
)
from PyQt6.QtCore import Qt

from src.ui.theme import ThemeColors, ThemeFonts


class BaseCard(QWidget):
    """
    所有卡片的抽象基座。

    结构：
        ┌──────────────────────────────────────┐
        │ [Icon] Title                         │
        │        Subtitle        [Actions]     │  ← Header
        ├──────────────────────────────────────┤
        │                                      │
        │  Body (任意 QWidget)                  │
        │                                      │
        ├──────────────────────────────────────┤
        │  Footer (任意 QWidget)                │
        └──────────────────────────────────────┘

    子类化：
        class HeroCard(BaseCard):
            def __init__(self):
                super().__init__()
                self.setTitle("Good Evening")
                self.setSubtitle("张同学")
                ...

    用法：
        card = BaseCard()
        card.setTitle("章节进度")
        card.setSubtitle("3/6 已完成")
        card.setIcon("📚")
        card.setBody(some_widget)
        card.setFooter(footer_widget)
    """

    def __init__(self, parent: QWidget = None):
        super().__init__(parent)
        self.setObjectName("baseCard")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self._build_structure()

    # ═══════════════════════════════════════════════════
    # 骨架
    # ═══════════════════════════════════════════════════

    def _build_structure(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ── Header ─────────────────────────────────
        self._header = self._build_header()
        root.addWidget(self._header)

        # ── Header / Body 分割线 ──────────────────
        self._header_divider = self._create_divider()
        root.addWidget(self._header_divider)

        # ── Body ───────────────────────────────────
        self._body_container = QWidget()
        self._body_container.setObjectName("baseCardBody")
        self._body_layout = QVBoxLayout(self._body_container)
        self._body_layout.setContentsMargins(0, 0, 0, 0)
        self._body_layout.setSpacing(0)
        root.addWidget(self._body_container, 1)

        # ── Body / Footer 分割线 ──────────────────
        self._footer_divider = self._create_divider()
        root.addWidget(self._footer_divider)

        # ── Footer ─────────────────────────────────
        self._footer_container = QWidget()
        self._footer_container.setObjectName("baseCardFooter")
        self._footer_layout = QVBoxLayout(self._footer_container)
        self._footer_layout.setContentsMargins(0, 0, 0, 0)
        self._footer_layout.setSpacing(0)
        self._footer_container.setVisible(False)
        root.addWidget(self._footer_container)

    @staticmethod
    def _create_divider() -> QFrame:
        """创建一条水平分割线（默认隐藏，有内容时自动显示）"""
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFixedHeight(1)
        line.setVisible(False)
        line.setObjectName("baseCardDivider")
        return line

    # ── Header 子布局 ──────────────────────────────

    def _build_header(self) -> QWidget:
        container = QWidget()
        container.setObjectName("baseCardHeader")

        row = QHBoxLayout(container)
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(0)

        # ── 左侧：Icon + Title / Subtitle ──────────
        left = QHBoxLayout()
        left.setSpacing(12)

        # Icon
        self._icon_label = QLabel()
        self._icon_label.setObjectName("baseCardIcon")
        self._icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._icon_label.setVisible(False)
        left.addWidget(self._icon_label)

        # Title + Subtitle
        text_col = QVBoxLayout()
        text_col.setSpacing(2)

        self._title_label = QLabel()
        self._title_label.setObjectName("baseCardTitle")
        self._title_label.setVisible(False)
        text_col.addWidget(self._title_label)

        self._subtitle_label = QLabel()
        self._subtitle_label.setObjectName("baseCardSubtitle")
        self._subtitle_label.setVisible(False)
        text_col.addWidget(self._subtitle_label)

        left.addLayout(text_col)
        row.addLayout(left, 1)

        # ── 右侧：Actions ─────────────────────────
        self._header_actions_layout = QHBoxLayout()
        self._header_actions_layout.setSpacing(8)
        self._header_actions_layout.setAlignment(Qt.AlignmentFlag.AlignRight)
        row.addLayout(self._header_actions_layout)

        return container

    # ═══════════════════════════════════════════════════
    # Public API — Body
    # ═══════════════════════════════════════════════════

    def setBody(self, widget: QWidget):
        """
        设置 Body 区域的内容。

        参数：
            widget: 任意 QWidget
        """
        self._clear_layout(self._body_layout)
        self._body_layout.addWidget(widget)

    def bodyLayout(self) -> QVBoxLayout:
        """
        返回 Body 的布局，允许外部直接添加组件。

        用法：
            card.bodyLayout().addWidget(my_widget)
        """
        return self._body_layout

    # ═══════════════════════════════════════════════════
    # Public API — Footer
    # ═══════════════════════════════════════════════════

    def setFooter(self, widget: QWidget):
        """
        设置 Footer 区域的内容。

        参数：
            widget: 任意 QWidget（按钮、标签、状态等）
        """
        self._footer_container.setVisible(True)
        self._footer_divider.setVisible(True)
        self._clear_layout(self._footer_layout)
        self._footer_layout.addWidget(widget)

    def footerLayout(self) -> QVBoxLayout:
        """
        返回 Footer 的布局。

        用法：
            card.footerLayout().addWidget(my_button)
        """
        self._footer_container.setVisible(True)
        self._footer_divider.setVisible(True)
        return self._footer_layout

    # ═══════════════════════════════════════════════════
    # Public API — Header 属性
    # ═══════════════════════════════════════════════════

    def setTitle(self, text: str):
        self._title_label.setText(text)
        self._title_label.setVisible(bool(text))

    def title(self) -> str:
        return self._title_label.text()

    def setSubtitle(self, text: str):
        self._subtitle_label.setText(text)
        self._subtitle_label.setVisible(bool(text))

    def subtitle(self) -> str:
        return self._subtitle_label.text()

    def setIcon(self, text: str):
        self._icon_label.setText(text)
        self._icon_label.setVisible(bool(text))

    def icon(self) -> str:
        return self._icon_label.text()

    def addHeaderWidget(self, widget: QWidget):
        """
        向 Header 右侧添加操作组件。

        用法：
            card.addHeaderWidget(QPushButton("编辑"))
        """
        self._header_actions_layout.addWidget(widget)

    def _show_header_divider(self):
        """Body 或 Footer 有内容时显示 Header 分割线"""
        self._header_divider.setVisible(True)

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
                BaseCard._clear_layout(item.layout())


# ═══════════════════════════════════════════════════════════
# 独立运行测试
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import QApplication, QPushButton

    app = QApplication(sys.argv)

    container = QWidget()
    container.setStyleSheet("background-color: #F0F4F8;")
    root = QVBoxLayout(container)
    root.setContentsMargins(40, 40, 40, 40)

    # ── 完整示例 ──
    card = BaseCard()
    card.setIcon("📚")
    card.setTitle("章节进度")
    card.setSubtitle("3 / 6 已完成")
    card.addHeaderWidget(QPushButton("更多 ›"))

    body = QLabel("呼吸系统疾病：正确率 75%\n循环系统疾病：正确率 60%")
    body.setStyleSheet(f"color: {ThemeColors.TEXT_SECONDARY}; font-size: {ThemeFonts.SIZE_BODY}px;")
    card.setBody(body)

    footer = QLabel("最近更新：2026-07-18")
    footer.setStyleSheet(f"color: {ThemeColors.TEXT_HINT}; font-size: {ThemeFonts.SIZE_XS}px;")
    card.setFooter(footer)

    root.addWidget(card)
    root.addStretch()

    container.setWindowTitle("BaseCard — 独立测试")
    container.resize(520, 300)
    container.show()

    sys.exit(app.exec())
