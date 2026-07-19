"""
文件名：hero_card.py
功能说明：HeroCard — Dashboard V2 顶部欢迎卡片（QWidget 原生组件）
创建日期：2026-07-18
"""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt

from src.ui.theme import ThemeColors, ThemeFonts


class HeroCard(QWidget):
    """
    Dashboard V2 顶部欢迎卡片。

    布局：
        ┌──────────────────────────┐
        │  早上好，开启高效的一天 ☀️  │  ← Greeting
        │  张同学                    │  ← User Name
        │  今天继续坚持，加油！       │  ← Description
        └──────────────────────────┘

    用法：
        hero = HeroCard()
        hero.setGreeting("早上好 ☀️")
        hero.setUserName("张同学")
        hero.setDescription("今天继续坚持，加油！")
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("heroCard")

        # ── 布局 ──────────────────────────────────
        self._layout = QVBoxLayout(self)
        self._layout.setContentsMargins(0, 0, 0, 0)
        self._layout.setSpacing(4)
        self._layout.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

        # ── Greeting Label ─────────────────────────
        self._greeting_label = QLabel()
        self._greeting_label.setObjectName("heroGreeting")
        self._greeting_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_XXL}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        self._layout.addWidget(self._greeting_label)

        # ── User Label ─────────────────────────────
        self._user_label = QLabel()
        self._user_label.setObjectName("heroUser")
        self._user_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_HERO}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        self._layout.addWidget(self._user_label)

        # ── Description Label ──────────────────────
        self._desc_label = QLabel()
        self._desc_label.setObjectName("heroDescription")
        self._desc_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_BODY}px;"
            f"background: transparent;"
        )
        self._layout.addWidget(self._desc_label)

    # ── Public API ──────────────────────────────────

    def setGreeting(self, text: str):
        """设置问候语，如：早上好，开启高效的一天 ☀️"""
        self._greeting_label.setText(text)

    def setUserName(self, text: str):
        """设置用户名，如：张同学"""
        self._user_label.setText(text)

    def setDescription(self, text: str):
        """设置描述文字，如：今天继续坚持，加油！"""
        self._desc_label.setText(text)


# ═══════════════════════════════════════════════════════════
# 独立运行测试
# ═══════════════════════════════════════════════════════════

if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import QApplication

    app = QApplication(sys.argv)

    # 浅色背景以便观察
    container = QWidget()
    container.setStyleSheet("background-color: #F0F4F8;")
    layout = QVBoxLayout(container)
    layout.setContentsMargins(40, 40, 40, 40)

    hero = HeroCard()
    hero.setGreeting("早上好，开启高效的一天 ☀️")
    hero.setUserName("张同学")
    hero.setDescription("今天继续坚持，加油！")
    layout.addWidget(hero)
    layout.addStretch()

    container.setWindowTitle("HeroCard — 独立测试")
    container.resize(500, 260)
    container.show()

    sys.exit(app.exec())
