"""
文件名：chapter_page.py
功能说明：Learning Center V2 — 今日推荐 + 科目胶囊 + 章节卡片 + 最近学习 + 内嵌答题
创建日期：2026-06-10
最后更新：2026-07-19 — Learning Center V2 布局重构
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QPushButton, QScrollArea, QStackedWidget,
)
from PyQt6.QtCore import Qt

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.donut_chart import DonutChart
from src.ui.widgets.app_button import AppButton
from src.ui.widgets.page_transition import PageTransition
from src.ui.quiz_page import QuizPage
from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts
from src.ui.design_system import Duration
from src.ui.icons import AppIcons


class ChapterPage(QWidget):
    """Learning Center — 章节列表 + 答题（内嵌切换）"""

    COLS = 3

    def __init__(self, db=None, parent=None):
        super().__init__(parent)
        self._db = db
        self._current_subject_id = None
        self._subject_buttons = []
        self._chapter_cards = []
        self._chapters_data = []
        self._build_ui()

    # ═══════════════════════════════════════════════════
    # UI 构建
    # ═══════════════════════════════════════════════════

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # 内嵌 StackedWidget：列表 ↔ 答题
        self._stack = QStackedWidget()
        self._stack.setStyleSheet("background: transparent;")
        root.addWidget(self._stack, 1)

        # 第 0 页：Learning Center 列表
        self._list_page = QWidget()
        self._list_page.setStyleSheet("background: transparent;")
        self._build_list_page()
        self._stack.addWidget(self._list_page)

        # 第 1 页：答题界面
        self._quiz_page = QuizPage(db=self._db)
        self._quiz_page.back_requested.connect(self._on_back_from_quiz)
        self._quiz_page.quiz_finished.connect(self._on_quiz_finished)
        self._stack.addWidget(self._quiz_page)

        # V3: PageTransition 动画
        self._transition = PageTransition(self._stack)

    def _build_list_page(self):
        layout = QVBoxLayout(self._list_page)
        layout.setContentsMargins(
            ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN,
            ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN,
        )
        layout.setSpacing(ThemeDimens.SECTION_SPACING)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        # ── ① 页面标题 ────────────────────────────────
        layout.addWidget(self._build_page_title())

        # ── ② 今日推荐 ────────────────────────────────
        self._recommend_card = self._build_recommend_card()
        layout.addWidget(self._recommend_card)

        # ── ③ 全部科目 ────────────────────────────────
        layout.addWidget(self._build_section_title(AppIcons.BOOK, "全部科目"))

        # 科目胶囊行
        self._pills_layout = QHBoxLayout()
        self._pills_layout.setSpacing(ThemeDimens.ITEM_SPACING)
        self._pills_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        layout.addLayout(self._pills_layout)

        # 章节卡片网格（可滚动）
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")

        self._chapter_container = QWidget()
        self._chapter_container.setStyleSheet("background: transparent;")
        self._chapter_grid = QGridLayout(self._chapter_container)
        self._chapter_grid.setContentsMargins(0, 0, 0, 0)
        self._chapter_grid.setSpacing(ThemeDimens.ITEM_SPACING)
        self._chapter_grid.setAlignment(Qt.AlignmentFlag.AlignTop)
        scroll.setWidget(self._chapter_container)
        layout.addWidget(scroll, 1)

        # ── ④ 最近学习 ────────────────────────────────
        self._recent_card = self._build_recent_card()
        layout.addWidget(self._recent_card)

        # 空状态
        self._empty_label = QLabel("请先在「导入题库」中导入题目，即可开始闯关练习。")
        self._empty_label.setObjectName("placeholderDesc")
        self._empty_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._empty_label.setVisible(False)
        layout.addWidget(self._empty_label)

    # ═══════════════════════════════════════════════════
    # ① 页面标题
    # ═══════════════════════════════════════════════════

    def _build_page_title(self) -> QWidget:
        container = QWidget()
        container.setStyleSheet("background: transparent;")

        hbox = QHBoxLayout(container)
        hbox.setContentsMargins(0, 0, 0, 0)
        hbox.setSpacing(ThemeDimens.ITEM_SPACING)

        icon = QLabel(AppIcons.LEARNING)
        icon.setStyleSheet(
            f"font-size: 28px; background: transparent;"
        )
        hbox.addWidget(icon)

        title = QLabel("学习中心")
        title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_XXL}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        hbox.addWidget(title)
        hbox.addStretch()

        return container

    # ═══════════════════════════════════════════════════
    # ② 今日推荐
    # ═══════════════════════════════════════════════════

    def _build_recommend_card(self) -> GlassCard:
        card = GlassCard()
        card.setMinimumHeight(130)
        card.setStyleSheet(
            "QFrame#glassCard { background-color: rgba(255,255,255,0.70); }"
        )

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(24, 20, 24, 20)
        vbox.setSpacing(0)

        # 标题行
        title_row = QHBoxLayout()
        title_row.setSpacing(8)

        target_icon = QLabel(AppIcons.TARGET)
        target_icon.setStyleSheet("font-size: 16px; background: transparent;")
        title_row.addWidget(target_icon)

        title = QLabel("今日推荐")
        title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        title_row.addWidget(title)
        title_row.addStretch()
        vbox.addLayout(title_row)

        vbox.addSpacing(14)

        # 内容行：科目信息 + 进度 + 按钮
        content_row = QHBoxLayout()
        content_row.setSpacing(ThemeDimens.ITEM_SPACING)

        # 左侧：科目信息
        info_col = QVBoxLayout()
        info_col.setSpacing(4)

        info_row = QHBoxLayout()
        info_row.setSpacing(8)

        book_icon = QLabel(AppIcons.BOOK)
        book_icon.setStyleSheet("font-size: 18px; background: transparent;")
        info_row.addWidget(book_icon)

        sub_label = QLabel("继续学习 · 病理学")
        sub_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        info_row.addWidget(sub_label)
        info_col.addLayout(info_row)

        progress_label = QLabel("学习进度：78%")
        progress_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        info_col.addWidget(progress_label)

        content_row.addLayout(info_col, 1)

        # 右侧：按钮
        self._recommend_btn = AppButton("继续学习", variant=AppButton.PRIMARY)
        self._recommend_btn.clicked.connect(self._on_recommend_clicked)
        content_row.addWidget(self._recommend_btn)

        vbox.addLayout(content_row)

        return card

    # ═══════════════════════════════════════════════════
    # ③ 节标题（全部科目 / 最近学习）
    # ═══════════════════════════════════════════════════

    def _build_section_title(self, icon: str, text: str) -> QWidget:
        container = QWidget()
        container.setStyleSheet("background: transparent;")

        hbox = QHBoxLayout(container)
        hbox.setContentsMargins(0, 0, 0, 0)
        hbox.setSpacing(8)

        icon_label = QLabel(icon)
        icon_label.setStyleSheet("font-size: 18px; background: transparent;")
        hbox.addWidget(icon_label)

        title = QLabel(text)
        title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        hbox.addWidget(title)
        hbox.addStretch()

        return container

    # ═══════════════════════════════════════════════════
    # ④ 最近学习
    # ═══════════════════════════════════════════════════

    def _build_recent_card(self) -> GlassCard:
        card = GlassCard()
        card.setMinimumHeight(80)

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(24, 20, 24, 20)
        vbox.setSpacing(12)

        # 标题
        title_row = QHBoxLayout()
        title_row.setSpacing(8)

        clock_icon = QLabel(AppIcons.CLOCK)
        clock_icon.setStyleSheet("font-size: 16px; background: transparent;")
        title_row.addWidget(clock_icon)

        title = QLabel("最近学习")
        title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        title_row.addWidget(title)
        title_row.addStretch()
        vbox.addLayout(title_row)

        # 最近条目（占位）
        item = self._recent_item("呼吸系统疾病", "2 小时前")
        vbox.addWidget(item)

        return card

    def _recent_item(self, chapter_name: str, time_ago: str) -> QWidget:
        """构建最近学习条目"""
        item = QWidget()
        item.setStyleSheet(
            f"QWidget {{"
            f"  background-color: {ThemeColors.GRAY_100};"
            f"  border-radius: 10px;"
            f"}}"
        )

        row = QHBoxLayout(item)
        row.setContentsMargins(16, 12, 16, 12)
        row.setSpacing(12)

        icon_label = QLabel(AppIcons.EXPLAIN)
        icon_label.setStyleSheet("font-size: 16px; background: transparent;")
        row.addWidget(icon_label)

        name_label = QLabel(chapter_name)
        name_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_BODY}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        row.addWidget(name_label)

        row.addStretch()

        time_label = QLabel(time_ago)
        time_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        row.addWidget(time_label)

        return item

    # ═══════════════════════════════════════════════════
    # 数据刷新（保留原有业务逻辑）
    # ═══════════════════════════════════════════════════

    def refresh_data(self):
        if self._db is None:
            return
        subjects = self._db.get_subjects()
        self._build_subject_pills(subjects)
        if subjects:
            self._on_subject_selected(subjects[0]["id"])

    def _build_subject_pills(self, subjects: list[dict]):
        while self._pills_layout.count():
            item = self._pills_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        self._subject_buttons.clear()

        for s in subjects:
            btn = QPushButton(
                f"{s.get('icon', AppIcons.BOOK)}  {s['name']}"
            )
            btn.setObjectName("subjectPill")
            btn.setCheckable(True)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(
                lambda checked, sid=s["id"]: self._on_subject_selected(sid)
            )
            self._subject_buttons.append(btn)
            self._pills_layout.addWidget(btn)

        if self._subject_buttons:
            self._subject_buttons[0].setChecked(True)

    def _on_subject_selected(self, subject_id: int):
        self._current_subject_id = subject_id
        if self._db is None:
            return
        chapters = self._db.get_chapters_by_subject(subject_id)
        self._chapters_data = chapters
        self._build_chapter_cards(chapters)
        self._update_recommend_card(chapters)

    # ═══════════════════════════════════════════════════
    # 今日推荐更新
    # ═══════════════════════════════════════════════════

    def _update_recommend_card(self, chapters: list[dict]):
        """根据当前科目章节更新推荐卡片"""
        if not chapters:
            return
        # 找第一个未完成或进行中的章节推荐
        first = chapters[0]
        self._recommend_chapter_id = first["id"]
        self._recommend_chapter_name = first["name"]

    def _on_recommend_clicked(self):
        """点击「继续学习」按钮"""
        if hasattr(self, "_recommend_chapter_id"):
            self._start_quiz(self._recommend_chapter_id, self._recommend_chapter_name)

    # ═══════════════════════════════════════════════════
    # 章节卡片（保留解锁逻辑，升级样式）
    # ═══════════════════════════════════════════════════

    def _clear_chapters(self):
        while self._chapter_grid.count():
            item = self._chapter_grid.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        self._chapter_cards.clear()

    def _calc_unlock_status(self, chapters: list[dict]) -> dict:
        """计算每个章节的解锁状态。首章默认解锁。"""
        status = {}
        prev_rate = 1.0
        for i, ch in enumerate(chapters):
            if i == 0:
                status[ch["id"]] = True
            else:
                threshold = ch.get("unlock_threshold", 0.6)
                status[ch["id"]] = prev_rate >= threshold
            prev_rate = ch.get("correct_rate", 0.0)
        return status

    def _build_chapter_cards(self, chapters: list[dict]):
        self._clear_chapters()

        if not chapters:
            self._empty_label.setVisible(True)
            return

        self._empty_label.setVisible(False)
        unlock_status = self._calc_unlock_status(chapters)

        for idx, ch in enumerate(chapters):
            is_locked = not unlock_status.get(ch["id"], True)
            card = self._make_chapter_card(ch, is_locked)
            row, col = divmod(idx, self.COLS)
            self._chapter_grid.addWidget(card, row, col)

        for c in range(self.COLS):
            self._chapter_grid.setColumnStretch(c, 1)

    def _make_chapter_card(self, chapter: dict, is_locked: bool = False) -> GlassCard:
        card = GlassCard()
        card.setMinimumHeight(210)
        if is_locked:
            card.setStyleSheet(
                "QFrame#glassCard { background-color: rgba(255,255,255,0.30); }"
            )

        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(ThemeDimens.ITEM_SPACING)

        # 章节名称 + 锁图标
        header = QHBoxLayout()
        name = QLabel(chapter["name"])
        name.setObjectName("chapterName")
        header.addWidget(name)
        header.addStretch()
        if is_locked:
            lock_icon = QLabel(AppIcons.LOCK)
            lock_icon.setStyleSheet("font-size: 16px; background: transparent;")
            header.addWidget(lock_icon)
        layout.addLayout(header)

        # 环形图
        rate = chapter.get("correct_rate", 0.0)
        ring_color = ThemeColors.TEXT_HINT if is_locked else ThemeColors.SUCCESS
        donut = DonutChart(
            value=rate, color=ring_color,
            size=ThemeDimens.DONUT_SIZE_SM, ring_width=6,
            font_size=ThemeFonts.SIZE_SM,
        )
        layout.addWidget(donut, alignment=Qt.AlignmentFlag.AlignCenter)

        # 统计文字
        count = chapter["question_count"]
        if is_locked:
            stats = QLabel(f"{AppIcons.LOCK} 需先完成上一关（正确率 ≥60%）")
            stats.setObjectName("chapterLocked")
        else:
            stats = QLabel(f"{count} 题 · 正确率 {int(rate * 100)}%")
            stats.setObjectName("chapterStats")
        stats.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(stats)

        layout.addStretch()

        # 按钮
        has_questions = count > 0
        if is_locked:
            btn = AppButton("未解锁")
            btn.setEnabled(False)
        elif not has_questions:
            btn = AppButton("暂无题目")
            btn.setEnabled(False)
        else:
            btn = AppButton("开始练习", variant=AppButton.PRIMARY)
            ch_id = chapter["id"]
            ch_name = chapter["name"]
            btn.clicked.connect(
                lambda checked, cid=ch_id, cname=ch_name: self._start_quiz(cid, cname)
            )

        layout.addWidget(btn)

        # 保存引用
        card._donut = donut
        card._chapter_id = chapter["id"]
        return card

    # ═══════════════════════════════════════════════════
    # 答题流程（保留原有逻辑）
    # ═══════════════════════════════════════════════════

    def _start_quiz(self, chapter_id: int, chapter_name: str):
        self._quiz_page.load_chapter(chapter_id, chapter_name)
        self._transition.slide_left_to(1)

    def _on_back_from_quiz(self):
        self._transition.slide_right_to(0)
        self.refresh_data()

    def _on_quiz_finished(self, chapter_id: int, correct: int, total: int):
        pass
