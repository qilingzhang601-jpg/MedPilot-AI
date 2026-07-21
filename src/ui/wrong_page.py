"""
文件名：wrong_page.py
功能说明：错题本页 — 待复习列表 + 已掌握列表 + 内嵌复习答题
创建日期：2026-06-10
最后更新：2026-07-18 — Phase 5：完整错题复习系统
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QScrollArea, QStackedWidget,
    QFrame,
)
from PyQt6.QtCore import Qt

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.donut_chart import DonutChart
from src.ui.quiz import QuizPage
from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts
from src.services.quiz_service import QuizService


class WrongPage(QWidget):
    """错题本页 — 待复习 / 已掌握 + 复习答题"""

    def __init__(self, db=None, parent=None):
        super().__init__(parent)
        self._db = db
        self._svc = QuizService(db)
        self._pending_reviews = []
        self._mastered_reviews = []
        self._build_ui()

    # ── UI 构建 ───────────────────────────────────

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # 内嵌 StackedWidget：列表 ↔ 答题
        self._stack = QStackedWidget()
        self._stack.setStyleSheet("background: transparent;")
        root.addWidget(self._stack, 1)

        # 第 0 页：错题列表
        self._list_page = QWidget()
        self._list_page.setStyleSheet("background: transparent;")
        self._build_list_page()
        self._stack.addWidget(self._list_page)

        # 第 1 页：复习答题
        self._quiz_page = QuizPage(db=self._db)
        self._quiz_page.back_requested.connect(self._on_back_from_review)
        self._quiz_page.review_finished.connect(self._on_review_finished)
        self._stack.addWidget(self._quiz_page)

    def _build_list_page(self):
        layout = QVBoxLayout(self._list_page)
        layout.setContentsMargins(
            ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN,
            ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN
        )
        layout.setSpacing(ThemeDimens.SECTION_SPACING)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        # 标题
        title = QLabel("错题本")
        title.setStyleSheet(
            f"font-size: {ThemeFonts.SIZE_XL}px; font-weight: bold;"
            f"color: {ThemeColors.TEXT_PRIMARY}; background: transparent;"
        )
        layout.addWidget(title)

        # ── 统计卡片行 ──────────────────────────────
        stats_row = QHBoxLayout()
        stats_row.setSpacing(ThemeDimens.ITEM_SPACING)

        self._pending_card, self._pending_val, self._pending_sub = self._make_mini_stat(
            icon="📋", label="待复习", value="0",
            subtitle="今日到期", accent=ThemeColors.WARNING
        )
        stats_row.addWidget(self._pending_card, 1)

        self._mastered_card, self._mastered_val, self._mastered_sub = self._make_mini_stat(
            icon="✅", label="已掌握", value="0",
            subtitle="不再推送", accent=ThemeColors.SUCCESS
        )
        stats_row.addWidget(self._mastered_card, 1)

        self._rate_card, self._rate_val, self._rate_sub = self._make_mini_stat(
            icon="📊", label="掌握率", value="0%",
            subtitle="已掌握/总错题", accent=ThemeColors.PRIMARY,
            show_donut=True
        )
        stats_row.addWidget(self._rate_card, 1)

        layout.addLayout(stats_row)

        # ── 待复习区域 ──────────────────────────────
        layout.addWidget(self._section_title("📋 待复习"))
        self._pending_desc = QLabel("暂无待复习题目，答题后答错的题目会自动收录。")
        self._pending_desc.setObjectName("placeholderDesc")
        self._pending_desc.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._pending_desc.setVisible(False)
        layout.addWidget(self._pending_desc)

        self._pending_container = QVBoxLayout()
        self._pending_container.setSpacing(8)
        layout.addLayout(self._pending_container)

        # 开始复习按钮
        self._start_review_btn = QPushButton("▶ 开始复习（0 题）")
        self._start_review_btn.setObjectName("primaryBtn")
        self._start_review_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self._start_review_btn.setMinimumHeight(44)
        self._start_review_btn.clicked.connect(self._on_start_review)
        self._start_review_btn.setVisible(False)
        layout.addWidget(self._start_review_btn)

        # ── 已掌握区域 ──────────────────────────────
        layout.addWidget(self._section_title("✅ 已掌握"))
        self._mastered_desc = QLabel("暂无已掌握题目，连续答对 3 次即可掌握。")
        self._mastered_desc.setObjectName("placeholderDesc")
        self._mastered_desc.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._mastered_desc.setVisible(False)
        layout.addWidget(self._mastered_desc)

        self._mastered_container = QVBoxLayout()
        self._mastered_container.setSpacing(8)
        layout.addLayout(self._mastered_container)

        # 余白
        layout.addStretch()

    def _make_mini_stat(self, icon, label, value, subtitle, accent, show_donut=False):
        """构建迷你统计卡片"""
        card = GlassCard()
        card.setMinimumHeight(90)

        inner = QHBoxLayout(card)
        inner.setContentsMargins(16, 12, 16, 12)
        inner.setSpacing(12)

        # 图标
        icon_lbl = QLabel(icon)
        icon_lbl.setFixedSize(40, 40)
        icon_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon_lbl.setStyleSheet(
            f"background-color: {accent}22; border-radius: 20px; font-size: 18px;"
        )
        inner.addWidget(icon_lbl)

        # 文字
        text_col = QVBoxLayout()
        text_col.setSpacing(2)

        lbl = QLabel(label)
        lbl.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY}; font-size: {ThemeFonts.SIZE_SM - 1}px;"
            f"background: transparent;"
        )

        val = QLabel(value)
        val.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY}; font-size: {ThemeFonts.SIZE_STAT}px;"
            f"font-weight: bold; background: transparent;"
        )

        sub = QLabel(subtitle)
        sub.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT}; font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )

        text_col.addWidget(lbl)
        text_col.addWidget(val)
        text_col.addWidget(sub)
        inner.addLayout(text_col, 1)

        donut = None
        if show_donut:
            donut = DonutChart(
                value=0.0, color=accent, size=ThemeDimens.DONUT_SIZE_SM, ring_width=6,
                font_size=ThemeFonts.SIZE_XS,
            )
            inner.addWidget(donut)
            card._donut = donut

        card._val_label = val
        card._sub_label = sub
        return card, val, sub

    def _section_title(self, text):
        lbl = QLabel(text)
        lbl.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY}; font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold; background: transparent; margin-top: 4px;"
        )
        return lbl

    # ── 复习题目卡片 ──────────────────────────────

    def _make_review_item(self, item: dict, is_mastered: bool = False) -> GlassCard:
        """
        构建单个错题条目。

        参数：
            item: review_schedule + questions 联合查询结果
            is_mastered: 是否已掌握
        """
        card = GlassCard()
        card.setMinimumHeight(0)

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(16, 12, 16, 12)
        vbox.setSpacing(4)

        # 第一行：题干摘要 + 标签
        header = QHBoxLayout()
        header.setSpacing(8)

        text = item.get("question_text", "")
        snippet = text[:60] + ("…" if len(text) > 60 else "")
        q_lbl = QLabel(snippet)
        q_lbl.setWordWrap(True)
        q_lbl.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY}; font-size: {ThemeFonts.SIZE_BODY}px;"
            f"font-weight: bold; background: transparent;"
        )
        header.addWidget(q_lbl, 1)

        if is_mastered:
            badge = QLabel("已掌握")
            badge.setStyleSheet(
                f"background-color: {ThemeColors.SUCCESS_LIGHT};"
                f"color: {ThemeColors.SUCCESS}; font-size: {ThemeFonts.SIZE_XS}px;"
                f"font-weight: bold; border-radius: 4px; padding: 2px 8px;"
            )
            header.addWidget(badge)
        else:
            wrong = item.get("wrong_count", 0)
            badge = QLabel(f"错 {wrong} 次")
            badge.setStyleSheet(
                f"background-color: {ThemeColors.ERROR_LIGHT};"
                f"color: {ThemeColors.ERROR}; font-size: {ThemeFonts.SIZE_XS}px;"
                f"font-weight: bold; border-radius: 4px; padding: 2px 8px;"
            )
            header.addWidget(badge)

        vbox.addLayout(header)

        # 第二行：来源 + 复习信息
        info_row = QHBoxLayout()
        info_row.setSpacing(12)

        chapter = item.get("chapter_name", "")
        subject = item.get("subject_name", "")
        source = f"{subject} · {chapter}" if subject else chapter
        src_lbl = QLabel(source)
        src_lbl.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT}; font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        info_row.addWidget(src_lbl)

        if not is_mastered:
            next_date = item.get("next_review_date", "")
            date_lbl = QLabel(f"📅 下次复习：{next_date}")
        else:
            streak = item.get("correct_streak", 0)
            date_lbl = QLabel(f"🎯 连续答对 {streak} 次")
        date_lbl.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT}; font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        info_row.addWidget(date_lbl)

        info_row.addStretch()
        vbox.addLayout(info_row)

        return card

    # ── 数据刷新 ──────────────────────────────────

    def refresh_data(self):
        """从数据库加载最新错题数据"""
        if self._db is None:
            return

        self._pending_reviews = self._svc.get_pending_reviews()
        self._mastered_reviews = self._svc.get_mastered_reviews()

        self._update_stats()
        self._update_pending_list()
        self._update_mastered_list()

    def _update_stats(self):
        """更新顶部统计卡片"""
        pending_count = len(self._pending_reviews)
        mastered_count = len(self._mastered_reviews)
        total = pending_count + mastered_count
        rate = mastered_count / total if total > 0 else 0.0

        # 待复习
        self._pending_val.setText(str(pending_count))
        self._pending_sub.setText(
            "今日到期" if pending_count > 0 else "暂无待复习"
        )

        # 已掌握
        self._mastered_val.setText(str(mastered_count))
        self._mastered_sub.setText(
            f"掌握率 {int(rate * 100)}%" if total > 0 else "继续加油 💪"
        )

        # 掌握率
        self._rate_val.setText(f"{int(rate * 100)}%")
        self._rate_sub.setText(
            f"{mastered_count}/{total} 题" if total > 0 else "暂无错题"
        )

        # 环形图
        if hasattr(self._rate_card, "_donut"):
            self._rate_card._donut.set_value(rate)

        # 复习按钮
        if pending_count > 0:
            self._start_review_btn.setText(f"▶ 开始复习（{pending_count} 题）")
            self._start_review_btn.setVisible(True)
        else:
            self._start_review_btn.setVisible(False)

    def _update_pending_list(self):
        """刷新待复习列表"""
        self._clear_container(self._pending_container)

        if not self._pending_reviews:
            self._pending_desc.setVisible(True)
            return

        self._pending_desc.setVisible(False)
        for item in self._pending_reviews:
            card = self._make_review_item(item, is_mastered=False)
            self._pending_container.addWidget(card)

    def _update_mastered_list(self):
        """刷新已掌握列表"""
        self._clear_container(self._mastered_container)

        if not self._mastered_reviews:
            self._mastered_desc.setVisible(True)
            return

        self._mastered_desc.setVisible(False)
        for item in self._mastered_reviews:
            card = self._make_review_item(item, is_mastered=True)
            self._mastered_container.addWidget(card)

    def _clear_container(self, container: QVBoxLayout):
        """清空布局中的所有控件"""
        while container.count():
            item = container.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

    # ── 复习流程 ──────────────────────────────────

    def _on_start_review(self):
        """开始复习：加载待复习题目到答题界面"""
        if not self._pending_reviews or self._db is None:
            return

        # 将 review_schedule 条目转为 QuizPage 可用的题目格式
        question_ids = [r["question_id"] for r in self._pending_reviews]
        questions = self._svc.load_questions_by_ids(question_ids)

        if not questions:
            return

        self._quiz_page.load_questions(questions, title="错题复习")
        self._stack.setCurrentIndex(1)

    def _on_back_from_review(self):
        """从复习答题返回列表"""
        self._stack.setCurrentIndex(0)
        self.refresh_data()

    def _on_review_finished(self, correct: int, total: int):
        """复习完成后的处理"""
        # 数据已在 quiz_page 中通过 ReviewEngine 更新
        pass
