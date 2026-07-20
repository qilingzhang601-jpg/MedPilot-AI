"""
文件名：quiz_page.py
功能说明：答题界面 V3 — 选项高亮系统 + PageTransition 动画 + 收藏视觉切换 + AI 解析卡片
创建日期：2026-07-17
最后更新：2026-07-20 — Quiz V3：交互体验全面提升
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QScrollArea, QProgressBar, QStackedWidget,
)
from PyQt6.QtCore import Qt, pyqtSignal, QPropertyAnimation, QEasingCurve, QRect, QParallelAnimationGroup

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.donut_chart import DonutChart
from src.ui.widgets.app_button import AppButton
from src.ui.widgets.page_transition import PageTransition
from src.ui.widgets.toast import Toast
from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts
from src.ui.design_system import Spacing, Radius, Duration
from src.ui.icons import AppIcons


class QuizPage(QWidget):
    """答题界面 V3 — 支持闯关模式 (chapter) 和复习模式 (review)"""

    # 信号
    back_requested = pyqtSignal()
    quiz_finished = pyqtSignal(int, int, int)
    review_finished = pyqtSignal(int, int)

    def __init__(self, db=None, parent=None):
        super().__init__(parent)
        self._db = db
        self._questions = []
        self._current_idx = 0
        self._answers = {}
        self._results = {}
        self._chapter_id = None
        self._session_type = "chapter"
        self._start_time = None
        self._option_widgets = []
        self._explanation_visible = False

        # ── V3: 收藏状态（内存占位）──────────────────
        self._bookmarked = set()

        self._build_ui()

    # ═══════════════════════════════════════════════════════
    # UI 构建
    # ═══════════════════════════════════════════════════════

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # ── ① 顶部导航栏 ──────────────────────────────────
        layout.addWidget(self._build_topbar())

        # ── ② 题目卡片（固定部分）──────────────────────────
        self._question_card = self._build_question_card()
        layout.addWidget(self._question_card)

        # ── ③ 选项区域（滚动）─────────────────────────────
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")

        scroll_content = QWidget()
        scroll_content.setStyleSheet("background: transparent;")
        self._scroll_layout = QVBoxLayout(scroll_content)
        self._scroll_layout.setContentsMargins(
            ThemeDimens.PAGE_MARGIN, 0,
            ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN,
        )
        self._scroll_layout.setSpacing(Spacing.MD)

        # 选项布局
        self._options_layout = QVBoxLayout()
        self._options_layout.setSpacing(10)
        self._scroll_layout.addLayout(self._options_layout)

        # V3: AI 解析卡片
        self._explanation_card = self._build_explanation_card()
        self._explanation_card.setVisible(False)
        self._scroll_layout.addWidget(self._explanation_card)

        self._scroll_layout.addStretch()
        scroll.setWidget(scroll_content)
        layout.addWidget(scroll, 1)

        # ── ④ 底部导航栏 ──────────────────────────────────
        layout.addWidget(self._build_bottom_bar())

        # ── ⑤ 结果卡片（初始隐藏）──────────────────────────
        self._result_card = self._build_result_card()
        self._result_card.setVisible(False)
        layout.addWidget(self._result_card)

        # ── V3: 题间切换动画栈 ─────────────────────────────
        self._question_stack = QStackedWidget()
        self._question_stack.setStyleSheet("background: transparent;")
        self._transition = PageTransition(self._question_stack)
        self._question_stack.hide()  # 仅用于动画层

    # ═══════════════════════════════════════════════════════
    # ① 顶部导航栏
    # ═══════════════════════════════════════════════════════

    def _build_topbar(self) -> QWidget:
        bar = QWidget()
        bar.setObjectName("quizTopbar")
        bar.setFixedHeight(ThemeDimens.TOPBAR_HEIGHT)
        bar.setStyleSheet(
            f"QWidget#quizTopbar {{"
            f"  background: {ThemeColors.TOPBAR_BG};"
            f"  border-bottom: 1px solid {ThemeColors.DIVIDER};"
            f"}}"
        )

        hbox = QHBoxLayout(bar)
        hbox.setContentsMargins(16, 0, 16, 0)
        hbox.setSpacing(16)

        back_btn = QPushButton(f"{AppIcons.BACK} 返回")
        back_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        back_btn.setStyleSheet(
            f"QPushButton {{"
            f"  background: transparent; border: none;"
            f"  color: {ThemeColors.PRIMARY};"
            f"  font-size: {ThemeFonts.SIZE_BODY}px;"
            f"  padding: 4px 8px;"
            f"}}"
            f"QPushButton:hover {{ color: {ThemeColors.PRIMARY_HOVER}; }}"
        )
        back_btn.clicked.connect(self.back_requested.emit)
        hbox.addWidget(back_btn)

        self._chapter_label = QLabel()
        self._chapter_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        hbox.addWidget(self._chapter_label)

        hbox.addStretch()

        self._topbar_question_num = QLabel()
        self._topbar_question_num.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
            f"padding-right: 12px;"
        )
        hbox.addWidget(self._topbar_question_num)

        self._topbar_progress = QProgressBar()
        self._topbar_progress.setFixedSize(120, 4)
        self._topbar_progress.setTextVisible(False)
        self._topbar_progress.setStyleSheet(
            f"QProgressBar {{"
            f"  background-color: rgba(0,0,0,0.06);"
            f"  border: none; border-radius: 2px;"
            f"}}"
            f"QProgressBar::chunk {{"
            f"  background-color: {ThemeColors.PRIMARY};"
            f"  border-radius: 2px;"
            f"}}"
        )
        hbox.addWidget(self._topbar_progress)

        return bar

    # ═══════════════════════════════════════════════════════
    # ② Question Card
    # ═══════════════════════════════════════════════════════

    def _build_question_card(self) -> GlassCard:
        card = GlassCard()
        card.setObjectName("questionCard")
        card.setMinimumHeight(100)
        card.setStyleSheet(
            "QFrame#glassCard { background-color: rgba(255,255,255,0.72); }"
        )

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(28, 20, 28, 24)
        vbox.setSpacing(12)

        # 标签行：题目标签 + 收藏指示
        tag_row = QHBoxLayout()
        tag_row.setSpacing(8)

        tag = QLabel(f"  {AppIcons.QUESTION}  题目")
        tag.setFixedHeight(26)
        tag.setStyleSheet(
            f"background-color: {ThemeColors.PRIMARY_BG};"
            f"color: {ThemeColors.PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_XS}px;"
            f"font-weight: bold;"
            f"border-radius: {Radius.SM}px;"
            f"padding: 3px 12px;"
        )
        tag_row.addWidget(tag)

        # V3: 收藏标记
        self._question_bookmark_icon = QLabel("")
        self._question_bookmark_icon.setStyleSheet(
            f"font-size: 16px; background: transparent; color: {ThemeColors.WARNING};"
        )
        tag_row.addWidget(self._question_bookmark_icon)
        tag_row.addStretch()
        vbox.addLayout(tag_row)

        # 题干
        self._stem_label = QLabel()
        self._stem_label.setWordWrap(True)
        self._stem_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_LG}px;"
            f"line-height: 1.7;"
            f"background: transparent;"
        )
        vbox.addWidget(self._stem_label)

        return card

    # ═══════════════════════════════════════════════════════
    # V3: AI 解析卡片 — 重新设计
    # ═══════════════════════════════════════════════════════

    def _build_explanation_card(self) -> GlassCard:
        card = GlassCard()
        card.setStyleSheet(
            "QFrame#glassCard {"
            f" background-color: rgba(255,255,255,0.55);"
            f" border-left: 3px solid {ThemeColors.AI_INDIGO};"
            f"}}"
        )

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(24, 20, 24, 20)
        vbox.setSpacing(Spacing.MD)

        # -- AI header --
        header_row = QHBoxLayout()
        header_row.setSpacing(Spacing.INLINE)
        ai_icon = QLabel(AppIcons.AI)
        ai_icon.setStyleSheet("font-size: 20px; background: transparent;")
        header_row.addWidget(ai_icon)
        ai_title = QLabel("AI 解析")
        ai_title.setStyleSheet(
            f"color: {ThemeColors.AI_INDIGO};"
            f"font-size: {ThemeFonts.SIZE_MD}px; font-weight: bold;"
            f"background: transparent;"
        )
        header_row.addWidget(ai_title)
        header_row.addStretch()
        ai_badge = QLabel("  AI   ")
        ai_badge.setFixedHeight(22)
        ai_badge.setStyleSheet(
            f"background-color: {ThemeColors.AI_INDIGO}18;"
            f"color: {ThemeColors.AI_INDIGO};"
            f"font-size: {ThemeFonts.SIZE_XS}px; font-weight: bold;"
            f"border-radius: {Radius.SM}px; padding: 2px 8px;"
        )
        header_row.addWidget(ai_badge)
        vbox.addLayout(header_row)
        self._add_exp_divider(vbox)

        # -- check: why correct --
        self._exp_why_header, self._exp_why_body = self._exp_section("check", "why_correct", ThemeColors.SUCCESS)
        vbox.addWidget(self._exp_why_header)
        vbox.addWidget(self._exp_why_body)
        self._add_exp_divider(vbox)

        # -- cross A: why wrong --
        self._exp_wrong_a_header, self._exp_wrong_a_body = self._exp_section("cross", "why_wrong_a", ThemeColors.ERROR)
        vbox.addWidget(self._exp_wrong_a_header)
        vbox.addWidget(self._exp_wrong_a_body)

        # -- cross C: why wrong --
        self._exp_wrong_c_header, self._exp_wrong_c_body = self._exp_section("cross", "why_wrong_c", ThemeColors.ERROR)
        vbox.addWidget(self._exp_wrong_c_header)
        vbox.addWidget(self._exp_wrong_c_body)
        self._add_exp_divider(vbox)

        # -- summary --
        self._exp_summary_header, self._exp_summary_body = self._exp_section("pin", "summary", ThemeColors.AI_PURPLE)
        vbox.addWidget(self._exp_summary_header)
        vbox.addWidget(self._exp_summary_body)

        # -- mnemonic --
        self._exp_mnemonic_header, self._exp_mnemonic_body = self._exp_section("brain", "mnemonic", ThemeColors.AI_BLUE)
        vbox.addWidget(self._exp_mnemonic_header)
        vbox.addWidget(self._exp_mnemonic_body)

        return card

    # ═══════════════════════════════════════════════════════
    # ③ 底部导航栏 V3 — 使用 AppButton
    # ═══════════════════════════════════════════════════════

    def _build_bottom_bar(self) -> QWidget:
        bar = QWidget()
        bar.setObjectName("quizBottomBar")
        bar.setFixedHeight(64)
        bar.setStyleSheet(
            f"QWidget#quizBottomBar {{"
            f"  background: {ThemeColors.TOPBAR_BG};"
            f"  border-top: 1px solid {ThemeColors.DIVIDER};"
            f"}}"
        )

        hbox = QHBoxLayout(bar)
        hbox.setContentsMargins(24, 0, 24, 0)
        hbox.setSpacing(12)
        hbox.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        # 上一题
        self._prev_btn = AppButton("上一题", variant=AppButton.GHOST)
        self._prev_btn.clicked.connect(self._on_prev)
        hbox.addWidget(self._prev_btn)

        hbox.addStretch()

        # V3.1: 实时正确率
        self._accuracy_label = QLabel("正确率 --%")
        self._accuracy_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
            f"padding-right: 16px;"
        )
        hbox.addWidget(self._accuracy_label)

        # V3: 收藏 — 可切换视觉状态
        self._bookmark_btn = AppButton(f"{AppIcons.STAR} 收藏", variant=AppButton.GHOST)
        self._bookmark_btn.clicked.connect(self._on_bookmark)
        hbox.addWidget(self._bookmark_btn)

        # 解析
        self._explanation_btn = AppButton(f"{AppIcons.EXPLAIN} 解析", variant=AppButton.GHOST)
        self._explanation_btn.clicked.connect(self._on_toggle_explanation)
        hbox.addWidget(self._explanation_btn)

        # 下一题
        self._next_btn = AppButton("下一题", variant=AppButton.PRIMARY)
        self._next_btn.clicked.connect(self._on_next)
        hbox.addWidget(self._next_btn)

        return bar

    # ═══════════════════════════════════════════════════════
    # ⑤ 结果卡片
    # ═══════════════════════════════════════════════════════

    def _build_result_card(self) -> GlassCard:
        card = GlassCard()
        card.setStyleSheet(
            "QFrame#glassCard { background-color: rgba(255,255,255,0.70); }"
        )

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(32, 24, 32, 24)
        vbox.setSpacing(12)
        vbox.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self._result_title = QLabel()
        self._result_title.setStyleSheet(
            f"font-size: {ThemeFonts.SIZE_XL}px; font-weight: bold;"
            f"color: {ThemeColors.TEXT_PRIMARY};"
        )
        self._result_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vbox.addWidget(self._result_title)

        self._result_donut = DonutChart(
            value=0.0, color=ThemeColors.SUCCESS, size=100, ring_width=8
        )
        vbox.addWidget(self._result_donut, alignment=Qt.AlignmentFlag.AlignCenter)

        self._result_detail = QLabel()
        self._result_detail.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_BODY}px;"
        )
        self._result_detail.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vbox.addWidget(self._result_detail)

        self._result_hint = QLabel()
        self._result_hint.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
        )
        self._result_hint.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vbox.addWidget(self._result_hint)

        btn_row = QHBoxLayout()
        btn_row.setAlignment(Qt.AlignmentFlag.AlignCenter)
        btn_row.setSpacing(12)

        back_btn = AppButton("返回章节列表", variant=AppButton.SECONDARY)
        back_btn.clicked.connect(self.back_requested.emit)
        btn_row.addWidget(back_btn)

        vbox.addLayout(btn_row)
        return card

    # ═══════════════════════════════════════════════════════
    # V3: 选项按钮 — 增强高亮系统
    # ═══════════════════════════════════════════════════════

    def _build_option_button(self, letter: str) -> QPushButton:
        btn = QPushButton()
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.setMinimumHeight(54)
        btn.setStyleSheet(self._option_style(letter, "default"))
        btn.clicked.connect(lambda: self._on_option_clicked(letter))
        return btn

    def _option_style(self, letter: str, state: str) -> str:
        """
        V3 选项样式。

        state:
            'default'          → 白色底，灰色边框
            'selected_correct' → 绿色高亮 + ✅ 前缀（用户选对）
            'selected_wrong'   → 红色高亮 + ❌ 前缀（用户选错）
            'reveal_correct'   → 绿色边框高亮（正确但未被选）
            'dimmed'           → 半透明灰色（其他错误选项）
        """
        base = (
            f"QPushButton {{"
            f"  text-align: left;"
            f"  padding: 14px 18px;"
            f"  font-size: {ThemeFonts.SIZE_BODY}px;"
            f"  border-radius: {Radius.MD}px;"
            f"  border: 1.5px solid;"
        )

        if state == "default":
            base += (
                f"background-color: rgba(255,255,255,0.65);"
                f"border-color: rgba(0,0,0,0.06);"
                f"color: {ThemeColors.TEXT_PRIMARY};"
                f"}}"
                f"QPushButton:hover {{"
                f"  background-color: rgba(255,255,255,0.88);"
                f"  border-color: {ThemeColors.PRIMARY}66;"
                f"}}"
            )
        elif state == "selected_correct":
            base += (
                f"background-color: {ThemeColors.SUCCESS_BG};"
                f"border-color: {ThemeColors.SUCCESS};"
                f"color: {ThemeColors.TEXT_PRIMARY};"
                f"font-weight: bold;"
                f"}}"
            )
        elif state == "selected_wrong":
            base += (
                f"background-color: {ThemeColors.ERROR_LIGHT};"
                f"border-color: {ThemeColors.ERROR};"
                f"color: {ThemeColors.TEXT_PRIMARY};"
                f"font-weight: bold;"
                f"}}"
            )
        elif state == "reveal_correct":
            base += (
                f"background-color: {ThemeColors.SUCCESS_BG};"
                f"border-color: {ThemeColors.SUCCESS};"
                f"color: {ThemeColors.TEXT_PRIMARY};"
                f"}}"
            )
        elif state == "dimmed":
            base += (
                f"background-color: rgba(255,255,255,0.30);"
                f"border-color: rgba(0,0,0,0.03);"
                f"color: {ThemeColors.GRAY_400};"
                f"}}"
            )

        return base

    # ═══════════════════════════════════════════════════════
    # 题目加载（业务逻辑不变）
    # ═══════════════════════════════════════════════════════

    def load_chapter(self, chapter_id: int, chapter_name: str):
        if self._db is None:
            return
        self._chapter_id = chapter_id
        self._chapter_name = chapter_name
        self._session_type = "chapter"
        self._questions = self._db.get_questions_by_chapter(chapter_id)
        self._current_idx = 0
        self._answers = {}
        self._results = {}
        self._bookmarked.clear()

        import datetime
        self._start_time = datetime.datetime.now()

        self._chapter_label.setText(chapter_name)
        self._result_card.setVisible(False)
        self._content_visible(True)

        if self._questions:
            self._show_question(0)
        else:
            self._stem_label.setText("该章节暂无题目。")
            self._clear_options()

    def load_questions(self, questions: list[dict], title: str = "复习模式"):
        self._chapter_id = None
        self._chapter_name = title
        self._session_type = "review"
        self._questions = questions
        self._current_idx = 0
        self._answers = {}
        self._results = {}
        self._bookmarked.clear()

        import datetime
        self._start_time = datetime.datetime.now()

        self._chapter_label.setText(f"📌 {title}")
        self._result_card.setVisible(False)
        self._content_visible(True)

        if self._questions:
            self._show_question(0)
        else:
            self._stem_label.setText("暂无待复习题目。")
            self._clear_options()

    def _content_visible(self, visible: bool):
        """控制答题内容区域的显隐"""
        self._question_card.setVisible(visible)
        self._prev_btn.setVisible(visible)
        self._next_btn.setVisible(visible)
        self._bookmark_btn.setVisible(visible)
        self._explanation_btn.setVisible(visible)

    def _show_question(self, idx: int):
        if idx < 0 or idx >= len(self._questions):
            return

        self._current_idx = idx
        q = self._questions[idx]
        qid = q["id"]

        # 进度
        total = len(self._questions)
        self._topbar_progress.setMaximum(total)
        self._topbar_progress.setValue(idx + 1)
        self._topbar_question_num.setText(f"第 {idx + 1} / {total} 题")

        # V3: 答题卡片内容（题干 + 选项均在原位置更新）
        self._stem_label.setText(q["question_text"])

        # V3: 收藏状态图标
        self._question_bookmark_icon.setText(AppIcons.STAR_FILLED if qid in self._bookmarked else "")

        # 更新选项
        self._clear_options()
        options = [
            ("A", q.get("option_a", "")),
            ("B", q.get("option_b", "")),
            ("C", q.get("option_c", "")),
            ("D", q.get("option_d", "")),
        ]

        self._option_widgets = []
        for letter, text in options:
            if not text:
                continue
            btn = self._build_option_button(letter)
            # V3: 选项文字带 emoji 指示器
            if qid in self._answers:
                user_ans = self._answers[qid]
                correct_ans = q.get("_correct_answer", "")
                if letter == user_ans:
                    state = "selected_correct" if self._results.get(qid, False) else "selected_wrong"
                elif letter in correct_ans:
                    state = "reveal_correct"
                else:
                    state = "dimmed"
                btn.setStyleSheet(self._option_style(letter, state))
                btn.setEnabled(False)
                btn.setCursor(Qt.CursorShape.ArrowCursor)

                # V3: 添加结果图标前缀
                prefix = self._result_icon(letter, state)
                btn.setText(f"  {prefix} {letter}.  {text}")
            else:
                btn.setText(f"  {letter}.  {text}")

            self._option_widgets.append(btn)
            self._options_layout.addWidget(btn)

        # 解析区域
        if qid in self._answers:
            self._show_explanation(q)
        else:
            self._explanation_card.setVisible(False)
            self._explanation_visible = False

        # 导航按钮
        total = len(self._questions)
        self._prev_btn.setEnabled(idx > 0)
        if idx == total - 1:
            self._next_btn.setText(f" 完成")
        else:
            self._next_btn.setText(f"下一题")

        # V3: 更新收藏按钮状态
        self._update_bookmark_button()

        # V3.1: 更新正确率
        self._update_accuracy()

    def _result_icon(self, letter: str, state: str) -> str:
        """根据选项状态返回前导图标"""
        if state == "selected_correct":
            return "✅"
        elif state == "selected_wrong":
            return "❌"
        elif state == "reveal_correct":
            return "✓"
        else:
            return ""

    # ── 选项清理 ──────────────────────────────────────

    def _clear_options(self):
        while self._options_layout.count():
            item = self._options_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        self._option_widgets = []

    def _update_accuracy(self):
        """V3.1: 刷新底部正确率显示"""
        if not self._answers:
            self._accuracy_label.setText("正确率 --%")
            return
        correct = sum(1 for v in self._results.values() if v)
        rate = correct / len(self._answers)
        self._accuracy_label.setText(f"正确率 {int(rate * 100)}%")

    # ═══════════════════════════════════════════════════════
    # V3.1: AI 解析 — 7段式布局 + 填充逻辑
    # ═══════════════════════════════════════════════════════

    @staticmethod
    def _exp_section(icon_key: str, title_placeholder: str, accent: str):
        """创建解析段落：(header_label, body_label) 元组"""
        header = QLabel()
        header.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        body = QLabel()
        body.setWordWrap(True)
        body.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_BODY}px;"
            f"line-height: 1.6;"
            f"background: transparent;"
            f"padding: {Spacing.SM}px;"
            f"background-color: {ThemeColors.GRAY_50};"
            f"border-radius: {Radius.SM}px;"
        )
        return header, body

    @staticmethod
    def _add_exp_divider(parent_layout):
        sep = QFrame()
        sep.setFrameShape(QFrame.Shape.HLine)
        sep.setStyleSheet(f"color: {ThemeColors.DIVIDER}; max-height: 1px;")
        parent_layout.addWidget(sep)

    def _show_explanation(self, q: dict):
        exp = q.get("explanation", "")
        if not exp:
            self._explanation_card.setVisible(False)
            self._explanation_visible = False
            return

        correct_ans = q.get("_correct_answer", "")
        user_ans = self._answers.get(q["id"], "")
        chapter = self._chapter_name or "相关章节"

        # -- check: why correct --
        self._exp_why_header.setText(f"✔ 为什么选 {correct_ans}")
        self._exp_why_body.setText(exp)

        # -- cross: why wrong --
        wrong_opts = [ch for ch in ["A", "B", "C", "D"] if ch != correct_ans]
        for i, (header_lbl, body_lbl) in enumerate([
            (self._exp_wrong_a_header, self._exp_wrong_a_body),
            (self._exp_wrong_c_header, self._exp_wrong_c_body),
        ]):
            if i < len(wrong_opts):
                wo = wrong_opts[i]
                opt_text = q.get(f"option_{wo.lower()}", "")[:60]
                header_lbl.setText(f"❌ {wo} 为什么错")
                body_lbl.setText(
                    f"{opt_text} — 此选项不符合题意，待 AI 补充分析"
                    if opt_text else "待 AI 补充分析"
                )
            else:
                header_lbl.setText("❌ 干扰项分析")
                body_lbl.setText("待 AI 补充分析")

        # -- pin: summary --
        self._exp_summary_header.setText("📌 考点总结")
        self._exp_summary_body.setText(
            f"本题考察「{chapter}」知识点。正确答案为 {correct_ans}。待 DeepSeek 补充详细考点分析。"
        )

        # -- brain: mnemonic --
        self._exp_mnemonic_header.setText("🧠 记忆口诀")
        self._exp_mnemonic_body.setText("待 DeepSeek 生成记忆口诀…")

        self._explanation_card.setVisible(True)
        self._explanation_visible = True

    # ═══════════════════════════════════════════════════════
    # 答题交互（业务逻辑不变）
    # ═══════════════════════════════════════════════════════

    def _on_option_clicked(self, letter: str):
        qid = self._questions[self._current_idx]["id"]
        if qid in self._answers:
            return

        correct_ans = self._db.check_answer(qid)
        self._questions[self._current_idx]["_correct_answer"] = correct_ans
        is_correct = (letter in correct_ans)

        self._answers[qid] = letter
        self._results[qid] = is_correct

        self._db.save_answer(qid, letter, 1 if is_correct else 0, self._session_type)

        if self._session_type == "review":
            from src.core.review_engine import ReviewEngine
            engine = ReviewEngine(self._db)
            engine.record_review(qid, is_correct)
        elif not is_correct:
            self._db._execute("""
                INSERT OR IGNORE INTO review_schedule (question_id, wrong_count, next_review_date)
                VALUES (?, 1, date('now', '+1 day'))
            """, (qid,))
            self._db._execute("""
                UPDATE review_schedule
                SET wrong_count = wrong_count + 1,
                    correct_streak = 0,
                    next_review_date = date('now', '+1 day')
                WHERE question_id = ?
            """, (qid,))

        # V3: 更新选项样式 — 发送完整选项列表
        clicked_btn = None
        option_letters = ["A", "B", "C", "D"][:len(self._option_widgets)]
        for i, (letter_i, text_raw) in enumerate(zip(
            option_letters,
            [self._questions[self._current_idx].get(f"option_{ch.lower()}", "")
             for ch in option_letters]
        )):
            if i >= len(self._option_widgets):
                break
            btn = self._option_widgets[i]
            if letter_i == letter:
                clicked_btn = btn
                state = "selected_correct" if is_correct else "selected_wrong"
                prefix = "✅ " if is_correct else "❌ "
            elif letter_i in correct_ans:
                state = "reveal_correct"
                prefix = "✓ "
            else:
                state = "dimmed"
                prefix = ""
            btn.setStyleSheet(self._option_style(letter_i, state))
            btn.setText(f"  {prefix}{letter_i}.  {text_raw}")
            btn.setEnabled(False)
            btn.setCursor(Qt.CursorShape.ArrowCursor)

        # V3.1: 缩放动画 — 被点击的按钮
        self._animate_option_scale(clicked_btn)

        # V3.1: 更新正确率
        self._update_accuracy()

        self._show_explanation(self._questions[self._current_idx])

    # ═══════════════════════════════════════════════════════
    # V3: 导航 — 题间切换动画
    # ═══════════════════════════════════════════════════════

    def _on_prev(self):
        if self._current_idx > 0:
            self._show_question(self._current_idx - 1)
            # V3: 后退出场动画（从左侧滑入）
            self._animate_transition("right")

    def _on_next(self):
        total = len(self._questions)
        if self._current_idx < total - 1:
            self._show_question(self._current_idx + 1)
            # V3: 前进入场动画（从右侧滑入）
            self._animate_transition("left")
        else:
            self._show_result()

    def _animate_transition(self, direction: str):
        """
        V3: 在答题内容上叠加滑动动画。

        通过抓取当前内容截图 + QPropertyAnimation 模拟过渡。
        不影响业务逻辑。
        """
        from PyQt6.QtWidgets import QGraphicsOpacityEffect
        from PyQt6.QtCore import QPropertyAnimation, QEasingCurve, QRect, QParallelAnimationGroup

        # 抓取截图
        content_widget = self._question_card  # 用题干卡片作为代表
        pixmap = content_widget.grab()

        overlay = QLabel(self)
        overlay.setPixmap(pixmap)
        overlay.setGeometry(content_widget.geometry())
        overlay.setStyleSheet("background: transparent;")
        overlay.show()
        overlay.raise_()

        opacity = QGraphicsOpacityEffect(overlay)
        opacity.setOpacity(1.0)
        overlay.setGraphicsEffect(opacity)

        w = overlay.width()

        # 位移动画
        start_rect = QRect(0, 0, w, overlay.height()) if direction == "left" else QRect(0, 0, w, overlay.height())
        end_rect = QRect(-w // 4, 0, w, overlay.height()) if direction == "left" else QRect(w // 4, 0, w, overlay.height())

        pos_anim = QPropertyAnimation(overlay, b"geometry")
        pos_anim.setDuration(Duration.NORMAL)
        pos_anim.setStartValue(start_rect)
        pos_anim.setEndValue(end_rect)
        pos_anim.setEasingCurve(QEasingCurve.Type.InOutCubic)

        fade_anim = QPropertyAnimation(opacity, b"opacity")
        fade_anim.setDuration(Duration.NORMAL)
        fade_anim.setStartValue(1.0)
        fade_anim.setEndValue(0.0)
        fade_anim.setEasingCurve(QEasingCurve.Type.InCubic)

        group = QParallelAnimationGroup()
        group.addAnimation(pos_anim)
        group.addAnimation(fade_anim)
        group.finished.connect(overlay.deleteLater)
        group.start()

    def _animate_option_scale(self, btn: QPushButton):
        """
        V3.1: 150ms 缩放动画 — 1.0 → 1.02 → 1.0。

        通过临时调整按钮 geometry 模拟 scale 效果。
        """
        if btn is None:
            return
        orig_geo = btn.geometry()

        # 放大 2%（每边 1px）
        expanded = QRect(
            orig_geo.x() - 1, orig_geo.y() - 1,
            orig_geo.width() + 2, orig_geo.height() + 2,
        )

        anim_out = QPropertyAnimation(btn, b"geometry")
        anim_out.setDuration(80)
        anim_out.setStartValue(orig_geo)
        anim_out.setEndValue(expanded)
        anim_out.setEasingCurve(QEasingCurve.Type.OutQuad)

        anim_back = QPropertyAnimation(btn, b"geometry")
        anim_back.setDuration(80)
        anim_back.setStartValue(expanded)
        anim_back.setEndValue(orig_geo)
        anim_back.setEasingCurve(QEasingCurve.Type.InQuad)

        # 串行动画
        anim_out.finished.connect(anim_back.start)
        anim_out.start()

    # ═══════════════════════════════════════════════════════
    # V3: 收藏切换
    # ═══════════════════════════════════════════════════════

    def _on_bookmark(self):
        """V3: 切换收藏状态（占位逻辑 + Toast 反馈）"""
        if not self._questions:
            return
        qid = self._questions[self._current_idx]["id"]

        if qid in self._bookmarked:
            self._bookmarked.discard(qid)
            Toast.info(self.window(), "☆ 已取消收藏")
        else:
            self._bookmarked.add(qid)
            Toast.success(self.window(), "★ 已加入收藏")

        self._update_bookmark_button()
        self._question_bookmark_icon.setText(
            AppIcons.STAR_FILLED if qid in self._bookmarked else ""
        )

    def _update_bookmark_button(self):
        """V3: 更新收藏按钮的视觉状态"""
        if not self._questions:
            return
        qid = self._questions[self._current_idx]["id"]
        is_bookmarked = qid in self._bookmarked

        if is_bookmarked:
            self._bookmark_btn.setText(f"{AppIcons.STAR_FILLED} 已收藏")
            self._bookmark_btn.setVariant(AppButton.PRIMARY)
        else:
            self._bookmark_btn.setText(f"{AppIcons.STAR} 收藏")
            self._bookmark_btn.setVariant(AppButton.GHOST)

    # ═══════════════════════════════════════════════════════
    # 解析切换
    # ═══════════════════════════════════════════════════════

    def _on_toggle_explanation(self):
        qid = self._questions[self._current_idx]["id"]
        if qid not in self._answers:
            return
        exp = self._questions[self._current_idx].get("explanation", "")
        if not exp:
            return

        self._explanation_visible = not self._explanation_visible
        self._explanation_card.setVisible(self._explanation_visible)

    # ═══════════════════════════════════════════════════════
    # 结果展示（业务逻辑不变）
    # ═══════════════════════════════════════════════════════

    def _show_result(self):
        total = len(self._questions)
        correct = sum(1 for v in self._results.values() if v)

        self._question_card.setVisible(False)
        self._prev_btn.setVisible(False)
        self._next_btn.setVisible(False)
        self._bookmark_btn.setVisible(False)
        self._explanation_btn.setVisible(False)

        # 隐藏选项和解析
        self._clear_options()
        self._explanation_card.setVisible(False)

        rate = correct / total if total > 0 else 0.0
        self._result_donut.set_value(rate)
        self._result_detail.setText(f"答对 {correct} 题 / 共 {total} 题")

        if self._session_type == "review":
            self._result_title.setText("📌 复习完成！")
            if rate >= 0.9:
                hint = "掌握得很好，继续保持！"
            elif rate >= 0.6:
                hint = "继续加油，这些题目还会再次出现"
            else:
                hint = "别灰心，反复练习是记忆的关键"
        else:
            if rate >= 0.9:
                self._result_title.setText("🎉 太棒了！")
                hint = "你对本章节掌握得非常好"
            elif rate >= 0.6:
                self._result_title.setText("👍 不错！")
                hint = "已达到解锁下一关的要求"
            else:
                self._result_title.setText("💪 继续加油")
                hint = "建议多复习几遍再挑战下一关"

        self._result_hint.setText(hint)
        self._result_card.setVisible(True)

        if self._session_type == "review":
            self.review_finished.emit(correct, total)
        else:
            self.quiz_finished.emit(self._chapter_id, correct, total)
