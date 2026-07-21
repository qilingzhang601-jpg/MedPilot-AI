"""
HeroBanner — 页面顶部 Hero 区（问候 + 标题 + 可选右侧挂件），Dashboard / Analytics 统一使用
创建日期：2026-07-21
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel, QWidget
from PyQt6.QtCore import Qt

from src.ui.widgets.glass_card import GlassCard
from src.ui.theme import ThemeColors, ThemeFonts, get_greeting
from src.ui.design_system import Spacing
from src.ui.icons import AppIcons


class HeroBanner(GlassCard):
    """
    统一 Hero 横幅。

    用法：
        hero = HeroBanner("学习数据中心")
        hero.set_right_widget(donut_chart)       # 可选右侧挂件
    """

    def __init__(self, title: str, greeting_icon: str = AppIcons.SUN, parent=None):
        super().__init__(parent)
        self.setMinimumHeight(120)
        self.setStyleSheet("QFrame#glassCard { background-color: rgba(255,255,255,0.72); }")
        self._build(title, greeting_icon)

    def _build(self, title: str, greeting_icon: str):
        hbox = QHBoxLayout(self)
        hbox.setContentsMargins(28, 24, 28, 24); hbox.setSpacing(Spacing.ITEM)

        left = QVBoxLayout(); left.setSpacing(4)
        gr = QHBoxLayout(); gr.setSpacing(8)
        sun = QLabel(greeting_icon); sun.setStyleSheet("font-size: 18px; background: transparent;")
        gr.addWidget(sun)
        self._greeting = QLabel(get_greeting())
        self._greeting.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY}; font-size: {ThemeFonts.SIZE_LG}px; background: transparent;")
        gr.addWidget(self._greeting); gr.addStretch()
        left.addLayout(gr)

        self._title_lbl = QLabel(title)
        self._title_lbl.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY}; font-size: {ThemeFonts.SIZE_HERO}px;"
            f"font-weight: bold; background: transparent;")
        left.addWidget(self._title_lbl)
        hbox.addLayout(left, 1)

        self._right_area = QVBoxLayout(); self._right_area.setAlignment(Qt.AlignmentFlag.AlignCenter)
        hbox.addLayout(self._right_area)

    def set_right_widget(self, widget: QWidget):
        """在 Hero 右侧放置挂件（如 DonutChart）"""
        # 清空旧挂件
        while self._right_area.count():
            item = self._right_area.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        self._right_area.addWidget(widget, alignment=Qt.AlignmentFlag.AlignCenter)

    def set_title(self, text: str): self._title_lbl.setText(text)
    def refresh_greeting(self): self._greeting.setText(get_greeting())
