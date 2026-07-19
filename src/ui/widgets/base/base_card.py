"""
文件名：base/base_card.py
功能说明：BaseCard — 所有卡片的布局基座（Header / Body / Footer）
创建日期：2026-07-18
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QFrame,
)
from PyQt6.QtCore import Qt


class BaseCard(QWidget):
    """
    所有卡片的布局基座。

    结构：
        ┌──────────────────────────────────────┐
        │ [Icon] Title                         │
        │        Subtitle        [Actions]     │  ← Header
        ├──────────────────────────────────────┤
        │                                      │
        │  Content                             │
        │                                      │  ← Body
        ├──────────────────────────────────────┤
        │  Footer                              │
        └──────────────────────────────────────┘

    子类：
        class HeroCard(BaseCard): ...
        class AIScoreCard(BaseCard): ...
        class SubjectCard(BaseCard): ...
        class ExamCard(BaseCard): ...
        class WrongCard(BaseCard): ...

    用法：
        card = BaseCard()
        card.setTitle("章节进度")
        card.setSubtitle("3/6 已完成")
        card.setIcon("📚")
        card.addActionWidget(edit_btn)
        card.setContent(some_widget)
        card.addFooterWidget(status_label)
    """

    def __init__(self, parent: QWidget = None):
        super().__init__(parent)
        self.setObjectName("baseCard")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self._build()

    # ═══════════════════════════════════════════════════
    # 布局骨架
    # ═══════════════════════════════════════════════════

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ── Header ─────────────────────────────────
        self._header = self._create_header()
        root.addWidget(self._header)

        # ── Header 分割线 ──────────────────────────
        self._header_line = QFrame()
        self._header_line.setFrameShape(QFrame.Shape.HLine)
        self._header_line.setFixedHeight(1)
        self._header_line.setVisible(False)
        root.addWidget(self._header_line)

        # ── Body ───────────────────────────────────
        self._body = QWidget()
        self._body.setObjectName("baseCardBody")
        self._body_layout = QVBoxLayout(self._body)
        self._body_layout.setContentsMargins(0, 0, 0, 0)
        self._body_layout.setSpacing(0)
        root.addWidget(self._body, 1)

        # ── Body 分割线 ────────────────────────────
        self._footer_line = QFrame()
        self._footer_line.setFrameShape(QFrame.Shape.HLine)
        self._footer_line.setFixedHeight(1)
        self._footer_line.setVisible(False)
        root.addWidget(self._footer_line)

        # ── Footer ─────────────────────────────────
        self._footer = QWidget()
        self._footer.setObjectName("baseCardFooter")
        self._footer_layout = QVBoxLayout(self._footer)
        self._footer_layout.setContentsMargins(0, 0, 0, 0)
        self._footer_layout.setSpacing(0)
        self._footer.setVisible(False)
        root.addWidget(self._footer)

    # ── Header ──────────────────────────────────────

    def _create_header(self) -> QWidget:
        container = QWidget()
        container.setObjectName("baseCardHeader")

        row = QHBoxLayout(container)
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(0)

        # 左侧：Icon + Title / Subtitle
        left = QHBoxLayout()
        left.setSpacing(12)

        # Icon
        self._icon = QLabel()
        self._icon.setObjectName("baseCardIcon")
        self._icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._icon.setVisible(False)
        left.addWidget(self._icon)

        # Title / Subtitle
        text = QVBoxLayout()
        text.setSpacing(2)

        self._title = QLabel()
        self._title.setObjectName("baseCardTitle")
        self._title.setVisible(False)
        text.addWidget(self._title)

        self._subtitle = QLabel()
        self._subtitle.setObjectName("baseCardSubtitle")
        self._subtitle.setVisible(False)
        text.addWidget(self._subtitle)

        left.addLayout(text)
        row.addLayout(left, 1)

        # 右侧：Actions
        self._actions = QHBoxLayout()
        self._actions.setSpacing(8)
        self._actions.setAlignment(Qt.AlignmentFlag.AlignRight)
        row.addLayout(self._actions)

        return container

    # ═══════════════════════════════════════════════════
    # Header API
    # ═══════════════════════════════════════════════════

    def setTitle(self, text: str):
        self._title.setText(text)
        self._title.setVisible(bool(text))

    def setSubtitle(self, text: str):
        self._subtitle.setText(text)
        self._subtitle.setVisible(bool(text))

    def setIcon(self, text: str):
        self._icon.setText(text)
        self._icon.setVisible(bool(text))

    def addActionWidget(self, widget: QWidget):
        """向 Header 右侧添加操作组件"""
        self._actions.addWidget(widget)

    # 属性访问
    def title(self) -> str:     return self._title.text()
    def subtitle(self) -> str:  return self._subtitle.text()
    def icon(self) -> str:      return self._icon.text()

    def titleLabel(self) -> QLabel:      return self._title
    def subtitleLabel(self) -> QLabel:   return self._subtitle
    def iconLabel(self) -> QLabel:       return self._icon
    def headerActions(self) -> QHBoxLayout: return self._actions

    # ═══════════════════════════════════════════════════
    # Body API
    # ═══════════════════════════════════════════════════

    def setContent(self, widget: QWidget):
        """设置 Body 区域内容"""
        self._clear(self._body_layout)
        self._body_layout.addWidget(widget)

    def contentLayout(self) -> QVBoxLayout:
        """返回 Body 布局"""
        return self._body_layout

    # ═══════════════════════════════════════════════════
    # Footer API
    # ═══════════════════════════════════════════════════

    def addFooterWidget(self, widget: QWidget):
        """向 Footer 区域添加组件"""
        self._footer.setVisible(True)
        self._footer_line.setVisible(True)
        self._footer_layout.addWidget(widget)

    def footerLayout(self) -> QVBoxLayout:
        self._footer.setVisible(True)
        self._footer_line.setVisible(True)
        return self._footer_layout

    # ═══════════════════════════════════════════════════
    # 子类可访问的内部控件
    # ═══════════════════════════════════════════════════

    def _headerWidget(self) -> QWidget:     return self._header
    def _bodyWidget(self) -> QWidget:       return self._body
    def _footerWidget(self) -> QWidget:     return self._footer
    def _headerLine(self) -> QFrame:        return self._header_line
    def _footerLine(self) -> QFrame:        return self._footer_line

    # ═══════════════════════════════════════════════════
    # Helper
    # ═══════════════════════════════════════════════════

    @staticmethod
    def _clear(layout):
        while layout.count():
            item = layout.takeAt(0)
            w = item.widget()
            if w:
                w.deleteLater()
            elif item.layout():
                BaseCard._clear(item.layout())


# ═══════════════════════════════════════════════════════════
# 独立运行测试
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import QApplication, QPushButton

    app = QApplication(sys.argv)

    win = QWidget()
    win.setStyleSheet("background-color: #F0F4F8;")
    rt = QVBoxLayout(win)
    rt.setContentsMargins(40, 40, 40, 40)

    card = BaseCard()
    card.setIcon("📚")
    card.setTitle("章节进度")
    card.setSubtitle("3 / 6 已完成")
    card.addActionWidget(QPushButton("更多"))

    body = QLabel("呼吸系统疾病：正确率 75%\n循环系统疾病：正确率 60%")
    card.setContent(body)

    foot = QLabel("最近更新：2026-07-18")
    card.addFooterWidget(foot)

    rt.addWidget(card)
    rt.addStretch()

    win.setWindowTitle("BaseCard — 独立测试")
    win.resize(520, 300)
    win.show()

    sys.exit(app.exec())
