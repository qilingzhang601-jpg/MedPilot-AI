"""
文件名：empty_state.py
功能说明：EmptyState — 统一空状态页面（icon / title / description / action）
创建日期：2026-07-20

用法：
    from src.ui.widgets.empty_state import EmptyState

    empty = EmptyState(
        icon="📋",
        title="暂无学习记录",
        description="开始今天第一道题吧",
        button_text="开始学习",
        on_button_click=lambda: print("go"),
    )
"""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt, pyqtSignal

from src.ui.theme import ThemeColors, ThemeFonts
from src.ui.design_system import Spacing, Radius
from src.ui.widgets.app_button import AppButton


class EmptyState(QWidget):
    """
    统一空状态组件。

    居中展示 icon + title + description + 可选操作按钮。

    用法：
        empty = EmptyState(
            icon=AppIcons.ANALYTICS,
            title="暂无数据",
            description="还没有学习记录，现在开始吧",
            button_text="去学习",
        )
        empty.buttonClicked.connect(handle_click)
    """

    # ── 信号 ──────────────────────────────────────────
    buttonClicked = pyqtSignal()

    def __init__(
        self,
        icon: str = "📦",
        title: str = "暂无内容",
        description: str = "",
        button_text: str | None = None,
        parent=None,
    ):
        """
        参数：
            icon: Emoji 或 Unicode 图标
            title: 主标题
            description: 副标题说明文字
            button_text: 操作按钮文字（None 则不显示按钮）
            parent: 父组件
        """
        super().__init__(parent)
        self._icon = icon
        self._title = title
        self._description = description
        self._button_text = button_text
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(Spacing.XXL, Spacing.XXL, Spacing.XXL, Spacing.XXL)
        layout.setSpacing(Spacing.SM)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # ── Icon ──────────────────────────────────────
        self._icon_label = QLabel(self._icon)
        self._icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._icon_label.setStyleSheet(
            f"font-size: 48px; background: transparent;"
        )
        layout.addWidget(self._icon_label)

        layout.addSpacing(Spacing.SM)

        # ── Title ─────────────────────────────────────
        self._title_label = QLabel(self._title)
        self._title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._title_label.setWordWrap(True)
        self._title_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_XL}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        layout.addWidget(self._title_label)

        # ── Description ───────────────────────────────
        if self._description:
            self._desc_label = QLabel(self._description)
            self._desc_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self._desc_label.setWordWrap(True)
            self._desc_label.setStyleSheet(
                f"color: {ThemeColors.TEXT_SECONDARY};"
                f"font-size: {ThemeFonts.SIZE_BODY}px;"
                f"background: transparent;"
            )
            layout.addWidget(self._desc_label)

        # ── Button ────────────────────────────────────
        if self._button_text:
            layout.addSpacing(Spacing.LG)
            btn_row = QVBoxLayout()
            btn_row.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self._button = AppButton(
                self._button_text,
                variant=AppButton.PRIMARY,
            )
            self._button.clicked.connect(self.buttonClicked.emit)
            btn_row.addWidget(self._button)
            layout.addLayout(btn_row)

    # ═══════════════════════════════════════════════════════
    # Public API
    # ═══════════════════════════════════════════════════════

    def setIcon(self, icon: str):
        """更换图标"""
        self._icon_label.setText(icon)

    def setTitle(self, title: str):
        """更换标题"""
        self._title_label.setText(title)

    def setDescription(self, description: str):
        """更换描述"""
        if hasattr(self, "_desc_label"):
            self._desc_label.setText(description)

    def on_button_click(self, callback):
        """绑定按钮点击回调（链式调用）"""
        self.buttonClicked.connect(callback)
        return self


# ═══════════════════════════════════════════════════════════
# 独立运行测试
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout

    app = QApplication(sys.argv)

    win = QWidget()
    win.setStyleSheet("background-color: #F0F4F8;")
    root = QVBoxLayout(win)
    root.setContentsMargins(40, 40, 40, 40)
    root.setAlignment(Qt.AlignmentFlag.AlignCenter)

    title = QLabel("EmptyState — 独立测试")
    title.setAlignment(Qt.AlignmentFlag.AlignCenter)
    title.setStyleSheet(f"font-size: 16px; font-weight: bold; color: {ThemeColors.TEXT_PRIMARY};")
    root.addWidget(title)
    root.addSpacing(20)

    # 带按钮
    empty1 = EmptyState(
        icon="📋",
        title="暂无学习记录",
        description="开始今天第一道题吧",
        button_text="开始学习",
    )
    empty1.buttonClicked.connect(lambda: print("点击了按钮"))
    root.addWidget(empty1)

    root.addSpacing(40)

    # 纯提示
    empty2 = EmptyState(
        icon="📊",
        title="暂无数据",
        description="数据将随着你的学习自动展示在这里",
    )
    root.addWidget(empty2)

    win.setWindowTitle("EmptyState — 独立测试")
    win.resize(500, 600)
    win.show()

    sys.exit(app.exec())
