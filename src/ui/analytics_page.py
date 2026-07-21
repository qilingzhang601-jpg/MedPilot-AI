"""
AnalyticsPage — 学习数据中心（~160行）
创建日期：2026-07-20 / 重构：2026-07-21
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QScrollArea,
)
from PyQt6.QtCore import Qt

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.analytics_chart import AnalyticsBarChart
from src.ui.widgets.donut_chart import DonutChart
from src.ui.widgets.subject_progress_card import SubjectProgressCard
from src.ui.widgets.ai_advice_card import AIAdviceCard
from src.ui.widgets.hero_banner import HeroBanner
from src.ui.widgets.stat_card import StatCard
from src.ui.widgets.section_title import SectionTitle
from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts
from src.ui.design_system import Spacing
from src.ui.icons import AppIcons
from src.services.analytics_service import AnalyticsService


class AnalyticsPage(QWidget):
    """学习数据中心"""

    def __init__(self, db=None, parent=None):
        super().__init__(parent)
        self._db = db
        self._svc = AnalyticsService(db)
        self._stats = self._svc.get_dashboard()
        self._trend = self._svc.get_trend()
        self._subjects = self._svc.get_subjects()
        self._build_ui()

    def _build_ui(self):
        root = QVBoxLayout(self); root.setContentsMargins(0,0,0,0); root.setSpacing(0)
        scroll = QScrollArea(); scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")
        content = QWidget(); content.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(content)
        layout.setContentsMargins(ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN,
                                   ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN)
        layout.setSpacing(Spacing.SECTION); layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        # -- ① Hero --
        self._hero = HeroBanner("学习数据中心")
        self._hero_donut = DonutChart(value=self._stats["correct_rate"],
            color=ThemeColors.SUCCESS, size=ThemeDimens.DONUT_SIZE_MD, ring_width=6)
        self._hero.set_right_widget(self._hero_donut)
        layout.addWidget(self._hero)

        # -- ② Stat cards --
        row = QHBoxLayout(); row.setSpacing(Spacing.ITEM)
        data = [
            (AppIcons.TIME, "今日学习", f"{self._stats['today_minutes']} min", ThemeColors.PRIMARY),
            (AppIcons.FIRE, "连续学习", f"{self._stats['streak_days']} 天", ThemeColors.ERROR),
            (AppIcons.CHART, "累计学习", f"{self._stats['total_minutes']} min", ThemeColors.AI_INDIGO),
            (AppIcons.TARGET, "正确率", f"{int(self._stats['correct_rate']*100)}%", ThemeColors.SUCCESS),
        ]
        self._stat_cards = []
        for icon, label, value, accent in data:
            card = StatCard(icon, label, value, accent); self._stat_cards.append(card); row.addWidget(card, 1)
        layout.addLayout(row)

        # -- ③ 7-day trend --
        layout.addWidget(self._build_trend_card())

        # -- ④ Subjects --
        layout.addWidget(SectionTitle("📊 各科掌握情况"))
        sub_row = QHBoxLayout(); sub_row.setSpacing(Spacing.ITEM)
        self._subject_cards = []
        for s in self._subjects:
            card = SubjectProgressCard()
            card.setSubject(name=s["name"], icon=s.get("icon", s.get("emoji", "")),
                           question_count=s.get("question_count", 0),
                           correct_rate=s.get("correct_rate", 0.0))
            self._subject_cards.append(card); sub_row.addWidget(card, 1)
        layout.addLayout(sub_row)

        # -- ⑤ AI --
        self._ai_card = AIAdviceCard()
        self._ai_card.setAdvice(
            "根据近期数据，西医综合正确率 72%，建议本周重点复习呼吸系统和内分泌章节。",
            "呼吸系统疾病")
        layout.addWidget(self._ai_card)
        layout.addStretch()
        scroll.setWidget(content); root.addWidget(scroll)

    def _build_trend_card(self) -> GlassCard:
        card = GlassCard(); card.setMinimumHeight(280)
        card.setStyleSheet("QFrame#glassCard { background-color: rgba(255,255,255,0.72); }")
        vbox = QVBoxLayout(card); vbox.setContentsMargins(24,20,24,20); vbox.setSpacing(Spacing.MD)
        vbox.addWidget(SectionTitle("最近 7 天学习趋势", AppIcons.BAR_CHART))
        self._trend_chart = AnalyticsBarChart()
        self._trend_chart.set_data(self._trend); self._trend_chart.set_target(60)
        vbox.addWidget(self._trend_chart, 1)
        return card

    def refresh_data(self):
        self._stats = self._svc.get_dashboard()
        self._trend = self._svc.get_trend()
        self._hero_donut.set_value(self._stats["correct_rate"])
        self._trend_chart.set_data(self._trend)
