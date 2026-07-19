"""
文件名：mission_card.py
功能说明：MissionCard — 首页今日学习任务卡片
创建日期：2026-07-19
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QFrame,
)
from PyQt6.QtCore import Qt

from src.ui.theme import ThemeColors, ThemeFonts, ThemeDimens, create_shadow
from src.ui.icons import AppIcons


class MissionCard(QWidget):
    """
    首页今日学习任务卡片。

    布局：
        ┌──────────────────────────────────────┐
        │  ☀️  Good Morning                     │
        │      张同学                           │
        ├──────────────────────────────────────┤
        │  📋  今日学习任务                      │
        │                                      │
        │  📚  病理学                           │
        │      ⏱ 预计学习：25分钟               │
        │      📈 完成后：AI Score +3           │
        ├──────────────────────────────────────┤
        │  [ 🚀  开始今日学习  ]                │
        └──────────────────────────────────────┘

    用法：
        card = MissionCard()
        card.setGreeting("Good Morning")
        card.setUsername("张同学")
        card.setSubject("病理学")
        card.setDuration("25分钟")
        card.setScoreReward("AI Score +3")
    """

    def __init__(self, parent: QWidget = None):
        super().__init__(parent)
        self.setObjectName("missionCard")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)

        self._build()
        self._apply_card_style()

    # ═══════════════════════════════════════════════════
    # 卡片外观
    # ═══════════════════════════════════════════════════

    def _apply_card_style(self):
        self.setStyleSheet(
            f"QWidget#missionCard {{"
            f"  background-color: {ThemeColors.CARD_BG};"
            f"  border: 1px solid {ThemeColors.CARD_BORDER_TOP};"
            f"  border-bottom: 1px solid {ThemeColors.CARD_BORDER_BOTTOM};"
            f"  border-right: 1px solid {ThemeColors.CARD_BORDER_BOTTOM};"
            f"  border-radius: {ThemeDimens.CARD_RADIUS}px;"
            f"}}"
        )
        self.setGraphicsEffect(create_shadow(blur_radius=20, offset_y=4, opacity=30))

    # ═══════════════════════════════════════════════════
    # 布局骨架
    # ═══════════════════════════════════════════════════

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 20)
        root.setSpacing(0)

        # ── ① 顶部：问候 + 用户名 ─────────────────────
        root.addWidget(self._build_header())

        # ── 分割线 ──────────────────────────────────
        root.addWidget(self._build_divider())

        # ── ② 中部：任务信息 ─────────────────────────
        root.addWidget(self._build_mission())

        # ── 分割线 ──────────────────────────────────
        root.addWidget(self._build_divider())

        # ── ③ 底部：开始按钮 ─────────────────────────
        root.addWidget(self._build_action())

    # ═══════════════════════════════════════════════════
    # ① 顶部 — 问候 + 用户名
    # ═══════════════════════════════════════════════════

    def _build_header(self) -> QWidget:
        container = QWidget()
        container.setStyleSheet("background: transparent;")

        vbox = QVBoxLayout(container)
        vbox.setContentsMargins(0, 0, 0, 0)
        vbox.setSpacing(2)

        # Greeting 行
        greeting_row = QHBoxLayout()
        greeting_row.setSpacing(8)

        sun = QLabel(AppIcons.SUN)
        sun.setStyleSheet(f"font-size: 16px; background: transparent;")
        greeting_row.addWidget(sun)

        self._greeting_label = QLabel("Good Morning")
        self._greeting_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_LG}px;"
            f"background: transparent;"
        )
        greeting_row.addWidget(self._greeting_label)
        greeting_row.addStretch()

        vbox.addLayout(greeting_row)

        # Username
        self._username_label = QLabel("张同学")
        self._username_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_HERO}px;"
            f"font-weight: bold;"
            f"background: transparent;"
            f"padding-left: 24px;"
        )
        vbox.addWidget(self._username_label)

        return container

    # ═══════════════════════════════════════════════════
    # ② 中部 — 今日学习任务
    # ═══════════════════════════════════════════════════

    def _build_mission(self) -> QWidget:
        container = QWidget()
        container.setStyleSheet("background: transparent;")

        vbox = QVBoxLayout(container)
        vbox.setContentsMargins(0, 16, 0, 16)
        vbox.setSpacing(0)

        # 节标题
        title_row = QHBoxLayout()
        title_row.setSpacing(8)

        clipboard = QLabel(AppIcons.PROGRESS)
        clipboard.setStyleSheet("font-size: 15px; background: transparent;")
        title_row.addWidget(clipboard)

        section_title = QLabel("今日学习任务")
        section_title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        title_row.addWidget(section_title)
        title_row.addStretch()

        vbox.addLayout(title_row)

        vbox.addSpacing(16)

        # 科目名
        subject_row = QHBoxLayout()
        subject_row.setSpacing(10)

        book = QLabel(AppIcons.BOOK)
        book.setStyleSheet("font-size: 18px; background: transparent;")
        subject_row.addWidget(book)

        self._subject_label = QLabel("病理学")
        self._subject_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_XXL}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        subject_row.addWidget(self._subject_label)
        subject_row.addStretch()

        vbox.addLayout(subject_row)

        vbox.addSpacing(12)

        # 元信息行
        meta = QHBoxLayout()
        meta.setSpacing(24)

        # 预计时间
        time_col = QHBoxLayout()
        time_col.setSpacing(6)

        clock = QLabel(AppIcons.CLOCK)
        clock.setStyleSheet("font-size: 13px; background: transparent;")
        time_col.addWidget(clock)

        self._duration_label = QLabel("预计学习：25分钟")
        self._duration_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        time_col.addWidget(self._duration_label)

        meta.addLayout(time_col)

        # AI 积分
        score_col = QHBoxLayout()
        score_col.setSpacing(6)

        chart = QLabel(AppIcons.CHART)
        chart.setStyleSheet("font-size: 13px; background: transparent;")
        score_col.addWidget(chart)

        self._score_label = QLabel("完成后：AI Score +3")
        self._score_label.setStyleSheet(
            f"color: {ThemeColors.AI_INDIGO};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        score_col.addWidget(self._score_label)

        meta.addLayout(score_col)
        meta.addStretch()

        vbox.addLayout(meta)

        return container

    # ═══════════════════════════════════════════════════
    # ③ 底部 — 开始按钮
    # ═══════════════════════════════════════════════════

    def _build_action(self) -> QWidget:
        container = QWidget()
        container.setStyleSheet("background: transparent;")

        vbox = QVBoxLayout(container)
        vbox.setContentsMargins(0, 12, 0, 4)
        vbox.setSpacing(0)

        self._action_btn = QPushButton("🚀  开始今日学习")
        self._action_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self._action_btn.setFixedHeight(44)
        self._action_btn.setStyleSheet(
            f"QPushButton {{"
            f"  background-color: {ThemeColors.PRIMARY};"
            f"  color: {ThemeColors.TEXT_ON_DARK};"
            f"  border: none;"
            f"  border-radius: 10px;"
            f"  font-size: {ThemeFonts.SIZE_MD}px;"
            f"  font-weight: bold;"
            f"}}"
            f"QPushButton:hover {{"
            f"  background-color: {ThemeColors.PRIMARY_HOVER};"
            f"}}"
        )
        vbox.addWidget(self._action_btn)

        return container

    # ═══════════════════════════════════════════════════
    # 分割线
    # ═══════════════════════════════════════════════════

    def _build_divider(self) -> QFrame:
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFixedHeight(1)
        line.setStyleSheet(
            f"background-color: {ThemeColors.DIVIDER_LIGHT};"
        )
        return line

    # ═══════════════════════════════════════════════════
    # 公开 API
    # ═══════════════════════════════════════════════════

    def setGreeting(self, text: str):
        """设置问候语，如 'Good Morning'"""
        self._greeting_label.setText(text)

    def setUsername(self, text: str):
        """设置用户名，如 '张同学'"""
        self._username_label.setText(text)

    def setSubject(self, text: str):
        """设置科目名称，如 '病理学'"""
        self._subject_label.setText(text)

    def setDuration(self, text: str):
        """设置预计时长，如 '预计学习：25分钟'"""
        self._duration_label.setText(text)

    def setScoreReward(self, text: str):
        """设置 AI 积分奖励，如 '完成后：AI Score +3'"""
        self._score_label.setText(text)

    # ── 按钮访问 ────────────────────────────────────

    def actionButton(self) -> QPushButton:
        """返回底部行动按钮，供外部连接信号"""
        return self._action_btn

    def greeting(self) -> str:
        return self._greeting_label.text()

    def username(self) -> str:
        return self._username_label.text()

    def subject(self) -> str:
        return self._subject_label.text()

    def duration(self) -> str:
        return self._duration_label.text()

    def scoreReward(self) -> str:
        return self._score_label.text()
