"""
文件名：home_page.py
功能说明：Dashboard V3 — Hero + 三卡行 + Progress + Subject + Recent + AI Advice
创建日期：2026-06-10
最后更新：2026-07-19 — Dashboard V3 组件化重构
"""

import datetime

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QScrollArea,
)
from PyQt6.QtCore import Qt

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.app_button import AppButton
from src.ui.widgets.progress_card import ProgressCard
from src.ui.widgets.ai_advice_card import AIAdviceCard
from src.ui.widgets.subject_progress_card import SubjectProgressCard
from src.ui.widgets.recent_card import RecentCard
from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts, get_greeting
from src.ui.icons import AppIcons


class HomePage(QWidget):
    """Dashboard V3 — 上下布局"""

    def __init__(self, db=None, parent=None):
        super().__init__(parent)
        self._db = db
        self._subject_cards = []
        self._build_ui()

    # ═══════════════════════════════════════════════════
    # UI 构建
    # ═══════════════════════════════════════════════════

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")

        content = QWidget()
        content.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(content)
        layout.setContentsMargins(
            ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN,
            ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN,
        )
        layout.setSpacing(ThemeDimens.SECTION_SPACING)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        # ── ① Hero 区域 ────────────────────────────────
        layout.addWidget(self._build_hero())

        # ── ② 三张信息卡片 ──────────────────────────────
        layout.addLayout(self._build_info_row())

        # ── ③ 今日学习进度 ──────────────────────────────
        self._progress_card = ProgressCard()
        layout.addWidget(self._progress_card)

        # ── ④ 科目学习 ──────────────────────────────────
        layout.addWidget(self._build_subject_header())
        self._subjects_layout = QHBoxLayout()
        self._subjects_layout.setSpacing(ThemeDimens.ITEM_SPACING)
        layout.addLayout(self._subjects_layout)

        # ── ⑤ 最近学习 ──────────────────────────────────
        self._recent_card = RecentCard()
        layout.addWidget(self._recent_card)

        # ── ⑥ AI 建议 ───────────────────────────────────
        self._ai_advice_card = AIAdviceCard()
        layout.addWidget(self._ai_advice_card)

        layout.addStretch()
        scroll.setWidget(content)
        root.addWidget(scroll)

    # ═══════════════════════════════════════════════════
    # ① Hero 区域
    # ═══════════════════════════════════════════════════

    def _build_hero(self) -> GlassCard:
        card = GlassCard()
        card.setMinimumHeight(140)
        card.setStyleSheet(
            "QFrame#glassCard { background-color: rgba(255,255,255,0.72); }"
        )

        hbox = QHBoxLayout(card)
        hbox.setContentsMargins(28, 24, 28, 24)
        hbox.setSpacing(ThemeDimens.ITEM_SPACING)

        # 左侧：问候 + 用户名
        left = QVBoxLayout()
        left.setSpacing(4)

        greeting_row = QHBoxLayout()
        greeting_row.setSpacing(8)
        sun = QLabel(AppIcons.SUN)
        sun.setStyleSheet("font-size: 18px; background: transparent;")
        greeting_row.addWidget(sun)

        self._greeting_label = QLabel(get_greeting())
        self._greeting_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_LG}px; background: transparent;"
        )
        greeting_row.addWidget(self._greeting_label)
        greeting_row.addStretch()
        left.addLayout(greeting_row)

        self._username_label = QLabel("张同学")
        self._username_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_HERO}px; font-weight: bold;"
            f"background: transparent;"
        )
        left.addWidget(self._username_label)

        hbox.addLayout(left, 1)

        # 右侧：倒计时 + AI Score
        right = QVBoxLayout()
        right.setSpacing(8)
        right.setAlignment(Qt.AlignmentFlag.AlignRight)

        self._countdown_label = QLabel(f"{AppIcons.TIME} 距离考研 126 天")
        self._countdown_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT};"
            f"font-size: {ThemeFonts.SIZE_SM}px; background: transparent;"
        )
        right.addWidget(self._countdown_label)

        self._score_display = QLabel(f"{AppIcons.AI} AI Score --")
        self._score_display.setStyleSheet(
            f"color: {ThemeColors.AI_INDIGO};"
            f"font-size: {ThemeFonts.SIZE_LG}px; font-weight: bold;"
            f"background: transparent;"
        )
        right.addWidget(self._score_display)

        hbox.addLayout(right)

        return card

    # ═══════════════════════════════════════════════════
    # ② 三张信息卡片行
    # ═══════════════════════════════════════════════════

    def _build_info_row(self) -> QHBoxLayout:
        row = QHBoxLayout()
        row.setSpacing(ThemeDimens.ITEM_SPACING)

        self._today_card = self._build_info_card(
            AppIcons.TARGET, "今日任务",
            "0 题待完成", ThemeColors.PRIMARY,
        )
        row.addWidget(self._today_card, 1)

        self._advice_card = self._build_info_card(
            AppIcons.BULB, "AI 建议",
            "复习呼吸系统", ThemeColors.AI_INDIGO,
        )
        row.addWidget(self._advice_card, 1)

        self._streak_card = self._build_info_card(
            AppIcons.FIRE, "连续学习",
            "0 天", ThemeColors.ERROR,
        )
        row.addWidget(self._streak_card, 1)

        return row

    def _build_info_card(self, icon: str, title: str, value: str, accent: str) -> GlassCard:
        card = GlassCard()
        card.setMinimumHeight(100)

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(20, 16, 20, 16)
        vbox.setSpacing(8)

        icon_lbl = QLabel(icon)
        icon_lbl.setStyleSheet(
            f"font-size: 22px; background: transparent; color: {accent};"
        )
        vbox.addWidget(icon_lbl)

        title_lbl = QLabel(title)
        title_lbl.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px; background: transparent;"
        )
        vbox.addWidget(title_lbl)

        value_lbl = QLabel(value)
        value_lbl.setStyleSheet(
            f"color: {accent};"
            f"font-size: {ThemeFonts.SIZE_LG}px; font-weight: bold;"
            f"background: transparent;"
        )
        value_lbl.setObjectName(f"infoValue_{title}")
        vbox.addWidget(value_lbl)

        card._value_label = value_lbl
        return card

    # ═══════════════════════════════════════════════════
    # ④ 科目学习标题
    # ═══════════════════════════════════════════════════

    def _build_subject_header(self) -> QWidget:
        container = QWidget()
        container.setStyleSheet("background: transparent;")
        hbox = QHBoxLayout(container)
        hbox.setContentsMargins(0, 0, 0, 0)
        hbox.setSpacing(8)

        icon = QLabel(AppIcons.BOOK)
        icon.setStyleSheet("font-size: 18px; background: transparent;")
        hbox.addWidget(icon)

        title = QLabel("科目学习")
        title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px; font-weight: bold;"
            f"background: transparent;"
        )
        hbox.addWidget(title)
        hbox.addStretch()
        return container

    # ═══════════════════════════════════════════════════
    # 刷新数据
    # ═══════════════════════════════════════════════════

    def refresh_data(self):
        if self._db is None:
            return

        self._greeting_label.setText(get_greeting())

        stats = self._db.get_home_stats()
        total = stats["total_answers"]
        rate = stats["correct_rate"]
        today = stats["today_answers"]
        streak = stats["streak_days"]

        # ① Hero
        self._score_display.setText(
            f"{AppIcons.AI} AI Score {max(0, min(100, int(rate * 100 + 10)))}"
        )

        # ② Info cards
        self._today_card._value_label.setText(
            f"{today} 题待完成" if today > 0 else "开始练习"
        )
        if total > 0:
            if rate < 0.6:
                advice = "复习病理学"
            elif rate < 0.8:
                advice = "学习生理学"
            else:
                advice = "挑战药理学"
        else:
            advice = "导入题库"
        self._advice_card._value_label.setText(advice)
        self._streak_card._value_label.setText(
            f"{streak} 天" if streak > 0 else "开始"
        )

        # ③ Progress
        self._progress_card.setProgress(today, total, rate)

        # ④ Subjects
        subjects = self._db.get_subjects()
        self._update_subjects(subjects)

        # ⑤ Recent
        records = self._db.get_recent_records(limit=3)
        self._recent_card.setRecords(records)

        # ⑥ AI Advice
        if total > 0:
            if rate < 0.6:
                self._ai_advice_card.setAdvice(
                    "你的正确率还有提升空间，建议从基础章节开始系统复习。",
                    "病理学",
                )
            elif rate < 0.8:
                self._ai_advice_card.setAdvice(
                    "保持当前节奏，重点突破薄弱章节。",
                    "生理学",
                )
            else:
                self._ai_advice_card.setAdvice(
                    "掌握得很好！可以尝试挑战更高难度的题目。",
                    "药理学",
                )

    def _update_subjects(self, subjects: list[dict]):
        # 清除旧卡片
        while self._subjects_layout.count():
            item = self._subjects_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        self._subject_cards.clear()

        for s in subjects:
            card = SubjectProgressCard()
            card.setSubject(
                name=s["name"],
                icon=s.get("icon", AppIcons.BOOK),
                question_count=s["question_count"],
                correct_rate=0.78,  # placeholder, replace with real data when available
            )
            self._subject_cards.append(card)
            self._subjects_layout.addWidget(card, 1)
