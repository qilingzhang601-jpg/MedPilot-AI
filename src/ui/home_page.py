"""
文件名：home_page.py
功能说明：首页 — Dashboard V2（Hero + AI Score + Countdown + 科目进度 + 最近记录）
创建日期：2026-06-10
最后更新：2026-07-18 — Dashboard V2 重构
"""

import datetime

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QFrame, QPushButton,
)
from PyQt6.QtCore import Qt

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.donut_chart import DonutChart
from src.ui.widgets.ai_score_card import AIScoreCard
from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts, get_greeting


class HomePage(QWidget):
    """首页 — Dashboard V2"""

    def __init__(self, db=None, parent=None):
        super().__init__(parent)
        self._db = db
        self._subjects_container = None
        self._recent_layout = None
        self._build_ui()

    # ═══════════════════════════════════════════════════
    # UI 构建
    # ═══════════════════════════════════════════════════

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(
            ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN,
            ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN
        )
        layout.setSpacing(ThemeDimens.SECTION_SPACING)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        # ── ① AI Hero 区域 ──────────────────────────
        layout.addWidget(self._build_hero())

        # ── ② AI Score + 统计卡片行 ──────────────────
        top_cards = QHBoxLayout()
        top_cards.setSpacing(ThemeDimens.ITEM_SPACING)

        # AI Score Card
        self._ai_card = self._build_ai_score_card()
        top_cards.addWidget(self._ai_card, 2)

        # Countdown Card
        self._countdown_card = self._build_countdown_card()
        top_cards.addWidget(self._countdown_card, 1)

        # Today Study Card
        self._today_card = self._build_today_card()
        top_cards.addWidget(self._today_card, 1)

        layout.addLayout(top_cards)

        # ── ③ 科目进度 ───────────────────────────────
        layout.addWidget(self._section_title("科目进度"))
        self._subjects_container = QHBoxLayout()
        self._subjects_container.setSpacing(ThemeDimens.ITEM_SPACING)
        layout.addLayout(self._subjects_container)

        # ── ④ 最近记录 ───────────────────────────────
        layout.addWidget(self._section_title("最近记录"))
        self._recent_card = GlassCard()
        self._recent_layout = QVBoxLayout(self._recent_card)
        self._recent_layout.setContentsMargins(24, 24, 24, 24)
        self._recent_layout.setSpacing(6)
        layout.addWidget(self._recent_card)

        layout.addStretch()

    # ═══════════════════════════════════════════════════
    # ① AI Hero 区域
    # ═══════════════════════════════════════════════════

    def _build_hero(self) -> GlassCard:
        card = GlassCard()
        card.setMinimumHeight(150)
        card.setStyleSheet("QFrame#glassCard { background-color: rgba(255,255,255,0.50); }")

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(24, 24, 24, 20)
        vbox.setSpacing(0)

        # ── 第一行：问候 + AI 徽章 ──────────────────
        top_row = QHBoxLayout()
        top_row.setSpacing(0)

        text_col = QVBoxLayout()
        text_col.setSpacing(2)

        self._hero_greeting = QLabel(get_greeting())
        self._hero_greeting.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_LG}px;"
            f"background: transparent;"
        )
        text_col.addWidget(self._hero_greeting)

        self._hero_name = QLabel("张同学")
        self._hero_name.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_HERO}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        text_col.addWidget(self._hero_name)

        self._hero_desc = QLabel(
            "今天继续努力，距离医学考研还有126天。"
        )
        self._hero_desc.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT};"
            f"font-size: {ThemeFonts.SIZE_BODY}px;"
            f"background: transparent;"
        )
        text_col.addWidget(self._hero_desc)

        top_row.addLayout(text_col, 1)

        # 右侧 AI 圆形徽章
        ai_badge = QLabel("🤖")
        ai_badge.setFixedSize(52, 52)
        ai_badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        ai_badge.setStyleSheet(
            f"background-color: {ThemeColors.AI_INDIGO}14;"
            f"font-size: 22px;"
            f"border-radius: 26px;"
            f"border: 1.5px solid {ThemeColors.AI_INDIGO}28;"
        )
        top_row.addWidget(ai_badge)

        vbox.addLayout(top_row)

        # ── 分割线 ──────────────────────────────────
        sep1 = QFrame()
        sep1.setFrameShape(QFrame.Shape.HLine)
        sep1.setFixedHeight(1)
        sep1.setStyleSheet(
            f"background-color: {ThemeColors.DIVIDER_LIGHT};"
            f"margin: 14px 0;"
        )
        vbox.addWidget(sep1)

        # ── AI 今日建议（紧凑版）─────────────────────
        tip_row = QHBoxLayout()
        tip_row.setSpacing(12)

        ai_label = QLabel("🤖 AI 今日建议")
        ai_label.setStyleSheet(
            f"color: {ThemeColors.AI_INDIGO};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        tip_row.addWidget(ai_label)

        self._ai_subject = QLabel("📚 建议学习：病理学")
        self._ai_subject.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        tip_row.addWidget(self._ai_subject)

        tip_row.addStretch()

        self._ai_time = QLabel("⏱ 预计20分钟  ·  📈 AI Score +3")
        self._ai_time.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        tip_row.addWidget(self._ai_time)

        vbox.addLayout(tip_row)

        return card

    # ═══════════════════════════════════════════════════
    # ② AI Score Card
    # ═══════════════════════════════════════════════════

    def _build_ai_score_card(self) -> GlassCard:
        wrap = GlassCard()
        wrap.setMinimumHeight(260)
        wrap.setStyleSheet("QFrame#glassCard { background-color: rgba(255,255,255,0.65); }")

        inner = QVBoxLayout(wrap)
        inner.setContentsMargins(24, 24, 24, 24)

        self._ai_score = AIScoreCard()
        inner.addWidget(self._ai_score)

        return wrap

    # ═══════════════════════════════════════════════════
    # ③ Countdown Card
    # ═══════════════════════════════════════════════════

    def _build_countdown_card(self) -> GlassCard:
        card = GlassCard()
        card.setMinimumHeight(260)

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(24, 24, 24, 24)
        vbox.setSpacing(0)

        icon = QLabel("⏳")
        icon.setStyleSheet("font-size: 20px; background: transparent;")
        vbox.addWidget(icon)

        vbox.addSpacing(8)

        title = QLabel("Countdown")
        title.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        vbox.addWidget(title)

        vbox.addStretch()

        self._countdown_val = QLabel("126")
        self._countdown_val.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_HERO}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        vbox.addWidget(self._countdown_val)

        self._countdown_unit = QLabel("Days")
        self._countdown_unit.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        vbox.addWidget(self._countdown_unit)

        return card

    # ═══════════════════════════════════════════════════
    # ③ 今日学习 Card
    # ═══════════════════════════════════════════════════

    def _build_today_card(self) -> GlassCard:
        card = GlassCard()
        card.setMinimumHeight(260)

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(24, 24, 24, 24)
        vbox.setSpacing(0)

        icon = QLabel("📊")
        icon.setStyleSheet("font-size: 20px; background: transparent;")
        vbox.addWidget(icon)

        vbox.addSpacing(8)

        title = QLabel("今日学习")
        title.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        vbox.addWidget(title)

        vbox.addStretch()

        self._today_time = QLabel("4h26min")
        self._today_time.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_LG}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        vbox.addWidget(self._today_time)

        self._today_rate = QLabel("82%")
        self._today_rate.setStyleSheet(
            f"color: {ThemeColors.SUCCESS};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        vbox.addWidget(self._today_rate)

        vbox.addSpacing(10)

        # 连续学习
        self._streak_label = QLabel("🔥 连续学习：146天")
        self._streak_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT};"
            f"font-size: {ThemeFonts.SIZE_XS}px;"
            f"background: transparent;"
        )
        vbox.addWidget(self._streak_label)

        return card

    # ═══════════════════════════════════════════════════
    # 节标题
    # ═══════════════════════════════════════════════════

    def _section_title(self, text):
        lbl = QLabel(text)
        lbl.setObjectName("sectionTitle")
        return lbl

    # ═══════════════════════════════════════════════════
    # 科目卡片
    # ═══════════════════════════════════════════════════

    def _make_subject_card(self, icon, name, question_count, bg, accent):
        card = GlassCard()
        card.setMinimumHeight(110)

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(16, 14, 16, 14)
        vbox.setSpacing(6)

        icon_lbl = QLabel(icon)
        icon_lbl.setObjectName("subjectIcon")

        name_lbl = QLabel(name)
        name_lbl.setObjectName("subjectName")

        count_lbl = QLabel(f"{question_count} 题")
        count_lbl.setObjectName("subjectCount")

        progress_bg = QFrame()
        progress_bg.setFixedHeight(ThemeDimens.MINI_PROGRESS_HEIGHT)
        progress_bg.setStyleSheet(
            f"background-color: {ThemeColors.DIVIDER}; border-radius: 2px;"
        )

        progress_fill = QFrame(progress_bg)
        progress_fill.setFixedHeight(ThemeDimens.MINI_PROGRESS_HEIGHT)
        progress_fill.setStyleSheet(
            f"background-color: {accent}; border-radius: 2px;"
        )
        progress_fill.setFixedWidth(0)

        vbox.addWidget(icon_lbl)
        vbox.addWidget(name_lbl)
        vbox.addWidget(count_lbl)
        vbox.addSpacing(4)
        vbox.addWidget(progress_bg)

        card._progress_fill = progress_fill
        card._progress_bg = progress_bg
        return card

    # ═══════════════════════════════════════════════════
    # 刷新数据（外部调用）
    # ═══════════════════════════════════════════════════

    def refresh_data(self):
        if self._db is None:
            return

        import datetime as dt_mod

        # 更新 Hero 问候语
        self._hero_greeting.setText(get_greeting())

        # 数据库统计
        stats = self._db.get_home_stats()
        total = stats["total_answers"]
        rate = stats["correct_rate"]
        today = stats["today_answers"]

        # 更新 Hero 描述
        if total > 0:
            self._hero_desc.setText(
                f"今天已答 {today} 题，正确率 {int(rate * 100)}%，继续保持！"
            )

        # 更新 AI 建议（紧凑单行）
        if total > 0:
            if rate < 0.6:
                self._ai_subject.setText("📚 建议复习：病理学")
                self._ai_time.setText("⏱ 预计30分钟  ·  📈 AI Score +5")
            elif rate < 0.8:
                self._ai_subject.setText("📚 建议学习：生理学")
                self._ai_time.setText("⏱ 预计20分钟  ·  📈 AI Score +3")
            else:
                self._ai_subject.setText("📚 建议挑战：药理学")
                self._ai_time.setText("⏱ 预计15分钟  ·  📈 AI Score +2")

        # 更新 AI Score（基于正确率推算）
        if total > 0:
            score = max(0, min(100, int(rate * 100 + 10)))
            self._ai_score.setScore(score)
            if score >= 90:
                self._ai_score.setLevel("Excellent")
                self._ai_score.setHint(f"超过{score}%的考生")
            elif score >= 70:
                self._ai_score.setLevel("Good")
                self._ai_score.setHint(f"超过{score}%的考生")
            else:
                self._ai_score.setLevel("Keep Going")
                self._ai_score.setHint("还有提升空间，加油！")

        # 更新今日学习（累计数据推算）
        if today > 0:
            avg_sec = 45  # 假设每题45秒
            total_sec = today * avg_sec
            h = total_sec // 3600
            m = (total_sec % 3600) // 60
            if h > 0:
                self._today_time.setText(f"{h}h{m}min")
            else:
                self._today_time.setText(f"{m}min")
        self._today_rate.setText(f"{int(rate * 100)}%" if total > 0 else "--")
        streak = stats["streak_days"]
        self._streak_label.setText(
            f"🔥 连续学习：{streak}天" if streak > 0 else "🔥 连续学习：开始你的第一天"
        )

        # 科目进度
        subjects = self._db.get_subjects()
        self._update_subjects(subjects)

        # 最近记录
        records = self._db.get_recent_records(limit=3)
        self._update_recent(records)

    def _update_subjects(self, subjects: list[dict]):
        container = self._subjects_container
        while container.count():
            item = container.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        accents = {
            "西医综合": (ThemeColors.SUBJECT_MEDICAL, ThemeColors.SUBJECT_MEDICAL),
            "考研英语": (ThemeColors.SUBJECT_ENGLISH, ThemeColors.SUBJECT_ENGLISH),
            "考研政治": (ThemeColors.SUBJECT_POLITICS, ThemeColors.SUBJECT_POLITICS),
        }

        for s in subjects:
            name = s["name"]
            icon = s["icon"] or "📚"
            bg, accent = accents.get(name, ("#F1F5F9", ThemeColors.PRIMARY))
            card = self._make_subject_card(icon, name, s["question_count"], bg, accent)
            container.addWidget(card, 1)

    def _update_recent(self, records: list[dict]):
        while self._recent_layout.count():
            item = self._recent_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        if not records:
            placeholder = QLabel("暂无学习记录，导入题库后开始练习吧！")
            placeholder.setObjectName("placeholderText")
            placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self._recent_layout.addWidget(placeholder)
            return

        for r in records:
            icon = "✅" if r["is_correct"] else "❌"
            subject = r["subject_name"] or "未知"
            chapter = r["chapter_name"] or ""
            text = r["question_text"] or ""
            snippet = text[:30] + ("…" if len(text) > 30 else "")

            line = QLabel(f"{icon}  {subject} · {chapter}  {snippet}")
            line.setObjectName("recordLine")
            self._recent_layout.addWidget(line)

        self._recent_layout.addStretch()
