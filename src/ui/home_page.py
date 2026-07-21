"""
HomePage — Dashboard V3（~220行）
创建日期：2026-06-10 / 重构：2026-07-21
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QScrollArea,
)
from PyQt6.QtCore import Qt

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.donut_chart import DonutChart
from src.ui.widgets.app_button import AppButton
from src.ui.widgets.progress_card import ProgressCard
from src.ui.widgets.ai_advice_card import AIAdviceCard
from src.ui.widgets.subject_progress_card import SubjectProgressCard
from src.ui.widgets.recent_card import RecentCard
from src.ui.widgets.hero_banner import HeroBanner
from src.ui.widgets.stat_card import StatCard
from src.ui.widgets.section_title import SectionTitle
from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts, get_greeting
from src.ui.design_system import Spacing
from src.ui.icons import AppIcons
from src.services.home_service import HomeService


class HomePage(QWidget):
    """Dashboard V3"""

    def __init__(self, db=None, parent=None):
        super().__init__(parent)
        self._db = db
        self._svc = HomeService(db)
        self._subject_cards = []
        self._build_ui()

    # ═══════════════════════════════════════════════════════
    # Build
    # ═══════════════════════════════════════════════════════

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0); root.setSpacing(0)

        scroll = QScrollArea(); scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")

        content = QWidget(); content.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(content)
        layout.setContentsMargins(ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN,
                                   ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN)
        layout.setSpacing(Spacing.SECTION); layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        # -- ① Hero --
        self._hero = HeroBanner("Dashboard")
        layout.addWidget(self._hero)

        # -- ② Stat cards --
        layout.addLayout(self._build_info_row())

        # -- ③ Progress --
        self._progress_card = ProgressCard()
        layout.addWidget(self._progress_card)

        # -- ④ Subjects --
        layout.addWidget(SectionTitle("科目学习", AppIcons.BOOK))
        self._subjects_layout = QHBoxLayout(); self._subjects_layout.setSpacing(Spacing.ITEM)
        layout.addLayout(self._subjects_layout)

        # -- ⑤ Recent --
        self._recent_card = RecentCard()
        layout.addWidget(self._recent_card)

        # -- ⑥ AI --
        self._ai_card = AIAdviceCard()
        layout.addWidget(self._ai_card)

        layout.addStretch()
        scroll.setWidget(content)
        root.addWidget(scroll)

    def _build_info_row(self) -> QHBoxLayout:
        row = QHBoxLayout(); row.setSpacing(Spacing.ITEM)
        cards_data = [
            (AppIcons.TARGET, "今日任务", "开始练习", ThemeColors.PRIMARY),
            (AppIcons.BULB,   "AI 建议", "复习呼吸系统", ThemeColors.AI_INDIGO),
            (AppIcons.FIRE,   "连续学习", "开始", ThemeColors.ERROR),
        ]
        self._info_cards = []
        for icon, label, value, accent in cards_data:
            card = StatCard(icon, label, value, accent)
            self._info_cards.append(card)
            row.addWidget(card, 1)
        return row

    # ═══════════════════════════════════════════════════════
    # Refresh
    # ═══════════════════════════════════════════════════════

    def refresh_data(self):
        if not self._svc: return
        self._hero.refresh_greeting()

        stats = self._svc.get_dashboard()
        total = stats["total_answers"]; rate = stats["correct_rate"]
        today = stats["today_answers"]; streak = stats["streak_days"]

        # Hero: AI Score
        self._hero.set_right_widget(self._build_score_label(rate))

        # Info cards
        cards = self._info_cards
        cards[0].set_value(f"{today} 题待完成" if today > 0 else "开始练习")
        cards[1].set_value(self._advice_text(rate, total))
        cards[2].set_value(f"{streak} 天" if streak > 0 else "开始")

        # Progress
        self._progress_card.setProgress(today, total, rate)

        # Subjects
        subjects = self._svc.get_subjects()
        self._update_subjects(subjects)

        # Recent
        self._recent_card.setRecords(self._svc.get_recent(limit=3))

        # AI — via AIService
        advice = self._svc.get_ai_advice(stats)
        subject = self._svc.get_ai_subject(stats)
        self._ai_card.setAdvice(advice, subject)

    def _build_score_label(self, rate: float) -> QLabel:
        score = max(0, min(100, int(rate * 100 + 10)))
        lbl = QLabel(f"{AppIcons.AI} AI Score {score}")
        lbl.setStyleSheet(
            f"color: {ThemeColors.AI_INDIGO}; font-size: {ThemeFonts.SIZE_LG}px;"
            f"font-weight: bold; background: transparent;")
        return lbl

    @staticmethod
    def _advice_text(rate: float, total: int) -> str:
        if total == 0: return "导入题库"
        if rate < 0.6: return "复习病理学"
        if rate < 0.8: return "学习生理学"
        return "挑战药理学"

    def _update_subjects(self, subjects: list[dict]):
        while self._subjects_layout.count():
            item = self._subjects_layout.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        self._subject_cards.clear()
        for s in subjects:
            card = SubjectProgressCard()
            card.setSubject(name=s["name"], icon=s.get("icon", AppIcons.BOOK),
                           question_count=s["question_count"], correct_rate=0.78)
            self._subject_cards.append(card)
            self._subjects_layout.addWidget(card, 1)
