"""
ExamPage — 考试控制器（~180行）
创建日期：2026-07-21

需要复用：
- QuestionCard / OptionButton     (quiz/widgets/)
- AppButton / ConfirmDialog / Toast / Loading  (widgets/)
- ProgressHeader 的模式           (内联顶部栏)
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QStackedWidget, QScrollArea, QLabel,
)
from PyQt6.QtCore import Qt

from src.ui.exam.exam_config_page import ExamConfigPage
from src.ui.exam.exam_result_page import ExamResultPage
from src.ui.exam.widgets.timer_widget import TimerWidget
from src.ui.exam.widgets.answer_sheet import AnswerSheet
from src.ui.quiz.widgets.question_card import QuestionCard
from src.ui.quiz.widgets.option_button import OptionButton
from src.ui.widgets.app_button import AppButton
from src.ui.widgets.confirm_dialog import ConfirmDialog
from src.ui.widgets.toast import Toast
from src.ui.widgets.loading import Loading
from src.ui.widgets.section_title import SectionTitle
from src.ui.theme import ThemeDimens, ThemeColors, ThemeFonts
from src.ui.design_system import Spacing
from src.ui.icons import AppIcons
from src.services.exam_service import ExamService


class ExamPage(QWidget):
    """考试控制器 — Config → Exam → Result 三页"""

    def __init__(self, db=None, parent=None):
        super().__init__(parent)
        self._svc = ExamService(db)
        self._current_idx = 0; self._question_count = 0
        self._option_widgets: list[OptionButton] = []
        self._build_ui(); self._wire_signals()

    # ═══════════════════════════════════════════════════════
    # Build
    # ═══════════════════════════════════════════════════════

    def _build_ui(self):
        root = QVBoxLayout(self); root.setContentsMargins(0, 0, 0, 0); root.setSpacing(0)
        self._stack = QStackedWidget(); self._stack.setStyleSheet("background: transparent;")
        root.addWidget(self._stack, 1)

        self._config_page = ExamConfigPage()
        self._stack.addWidget(self._config_page)  # 0

        self._exam_page = QWidget(); self._exam_page.setStyleSheet("background: transparent;")
        self._build_exam_layout()
        self._stack.addWidget(self._exam_page)    # 1

        self._result_page = ExamResultPage()
        self._stack.addWidget(self._result_page)  # 2

    def _build_exam_layout(self):
        layout = QVBoxLayout(self._exam_page); layout.setContentsMargins(0, 0, 0, 0); layout.setSpacing(0)

        # 顶栏：计时器 + 科目名
        bar = QWidget(); bar.setStyleSheet(f"background: {ThemeColors.TOPBAR_BG}; border-bottom: 1px solid {ThemeColors.DIVIDER};")
        bar.setFixedHeight(ThemeDimens.TOPBAR_HEIGHT)
        hb = QHBoxLayout(bar); hb.setContentsMargins(16, 0, 16, 0); hb.setSpacing(16)
        self._timer = TimerWidget(); hb.addWidget(self._timer); hb.addStretch()
        self._subject_title = QLabel(); self._subject_title.setStyleSheet(f"font-size: {ThemeFonts.SIZE_MD}px; font-weight: bold; color: {ThemeColors.TEXT_PRIMARY}; background: transparent;")
        hb.addWidget(self._subject_title)
        layout.addWidget(bar)

        # 题干卡片（复用 QuestionCard）
        self._question_card = QuestionCard()
        layout.addWidget(self._question_card)

        # 选项滚动区
        scroll = QScrollArea(); scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")
        sc = QWidget(); sc.setStyleSheet("background: transparent;")
        self._scroll_inner = QVBoxLayout(sc); self._scroll_inner.setSpacing(10)
        self._scroll_inner.setContentsMargins(ThemeDimens.PAGE_MARGIN, 0, ThemeDimens.PAGE_MARGIN, 0)
        # 答题卡（折叠区）
        self._answer_sheet = AnswerSheet()
        self._answer_sheet.setVisible(False)
        self._scroll_inner.addWidget(self._answer_sheet)
        self._scroll_inner.addSpacing(8)
        self._scroll_inner.addStretch()
        scroll.setWidget(sc); layout.addWidget(scroll, 1)

        # 底栏（复用 AppButton）
        self._build_bottom_bar()
        layout.addWidget(self._bottom_bar)

    def _build_bottom_bar(self):
        self._bottom_bar = QWidget()
        self._bottom_bar.setObjectName("quizBottomBar"); self._bottom_bar.setFixedHeight(64)
        self._bottom_bar.setStyleSheet(f"QWidget#quizBottomBar {{ background: {ThemeColors.TOPBAR_BG}; border-top: 1px solid {ThemeColors.DIVIDER}; }}")
        hbox = QHBoxLayout(self._bottom_bar); hbox.setContentsMargins(24, 0, 24, 0); hbox.setSpacing(12)
        hbox.setAlignment(Qt.AlignmentFlag.AlignVCenter)

        self._prev_btn = AppButton("上一题", variant=AppButton.GHOST)
        self._prev_btn.clicked.connect(lambda: self._navigate(-1)); hbox.addWidget(self._prev_btn)

        self._mark_btn = AppButton(f"{AppIcons.STAR} 标记", variant=AppButton.GHOST)
        self._mark_btn.clicked.connect(self._on_mark); hbox.addWidget(self._mark_btn)

        self._sheet_toggle = AppButton("📋 答题卡", variant=AppButton.GHOST)
        self._sheet_toggle.clicked.connect(lambda: self._answer_sheet.setVisible(not self._answer_sheet.isVisible()))
        hbox.addWidget(self._sheet_toggle)

        hbox.addStretch()

        self._index_label = QLabel("1 / 20")
        self._index_label.setStyleSheet(f"color: {ThemeColors.TEXT_SECONDARY}; font-size: {ThemeFonts.SIZE_SM}px; background: transparent; padding: 0 16px;")
        hbox.addWidget(self._index_label)

        self._progress_label = QLabel("已答: 0")
        self._progress_label.setStyleSheet(f"color: {ThemeColors.TEXT_HINT}; font-size: {ThemeFonts.SIZE_XS}px; background: transparent; padding-right: 12px;")
        hbox.addWidget(self._progress_label)

        hbox.addStretch()

        self._next_btn = AppButton("下一题", variant=AppButton.PRIMARY)
        self._next_btn.clicked.connect(lambda: self._navigate(1)); hbox.addWidget(self._next_btn)

        self._submit_btn = AppButton("交卷", variant=AppButton.PRIMARY)
        self._submit_btn.clicked.connect(self._on_submit_clicked); self._submit_btn.setVisible(False)
        hbox.addWidget(self._submit_btn)

    # ═══════════════════════════════════════════════════════
    # Signals
    # ═══════════════════════════════════════════════════════

    def _wire_signals(self):
        self._config_page.start_clicked.connect(self._on_start)
        self._timer.time_up.connect(self._auto_submit)
        self._result_page.back_clicked.connect(self._back_to_config)
        self._answer_sheet.question_clicked.connect(self._jump_to)

    # ═══════════════════════════════════════════════════════
    # Flow
    # ═══════════════════════════════════════════════════════

    def refresh_data(self):
        self._config_page.set_subjects(self._svc.get_subjects())

    def _on_start(self, subject_id: int, count: int, minutes: int):
        subjects = self._svc.get_subjects()
        name = next((s["name"] for s in subjects if s["id"] == subject_id), "考试")
        result = self._svc.start_exam(subject_id, count, minutes, name)
        if not result["ok"]: return
        self._current_idx = 0; self._question_count = result["data"]["question_count"]
        self._subject_title.setText(name)
        self._timer.start(result["data"]["time_seconds"])
        self._answer_sheet.init_sheet(self._question_count)
        self._answer_sheet.setVisible(False)
        self._stack.setCurrentIndex(1)
        self._show_question(0)

    def _back_to_config(self):
        self._timer.stop(); self._stack.setCurrentIndex(0); self.refresh_data()

    def _on_submit_clicked(self):
        """交卷 → ConfirmDialog 确认"""
        if ConfirmDialog.show(self, "确认交卷", "交卷后无法修改答案，确认提交吗？", mode="normal"):
            self._do_submit()

    def _auto_submit(self):
        self._do_submit()

    def _do_submit(self):
        self._timer.stop()
        stats = self._svc.submit_exam()
        if stats["ok"]:
            result_data = self._svc.generate_result(stats["data"])
            self._result_page.show_result(result_data)
        self._stack.setCurrentIndex(2)

    # ═══════════════════════════════════════════════════════
    # Question display (reuses QuestionCard + OptionButton)
    # ═══════════════════════════════════════════════════════

    def _show_question(self, idx: int):
        q = self._svc.get_question(idx)
        if q is None: return
        self._current_idx = idx; qid = q["id"]
        self._question_card.set_question(q["question_text"])
        self._clear_options()
        for letter, key in [("A","option_a"),("B","option_b"),("C","option_c"),("D","option_d")]:
            text = q.get(key, "")
            if not text: continue
            btn = OptionButton(letter); btn.set_option_text(text)
            btn.clicked.connect(lambda checked, l=letter: self._on_answer(l))
            user_ans = self._svc.get_answer(qid)
            if user_ans:
                btn.setText(f"  {letter}.  {text}  ← 已选"); btn.setEnabled(False)
                btn.setCursor(Qt.CursorShape.ArrowCursor)
            self._scroll_inner.insertWidget(1, btn)
            self._option_widgets.append(btn)
        total = self._question_count
        self._index_label.setText(f"{idx + 1} / {total}")
        self._progress_label.setText(f"已答: {self._svc.answered_count()}")
        self._mark_btn.setText(f"{AppIcons.STAR_FILLED} 已标记" if self._svc.is_marked(qid) else f"{AppIcons.STAR} 标记")
        self._mark_btn.setVariant(AppButton.PRIMARY if self._svc.is_marked(qid) else AppButton.GHOST)
        self._prev_btn.setEnabled(idx > 0)
        is_last = (idx == total - 1)
        self._next_btn.setVisible(not is_last); self._submit_btn.setVisible(is_last)
        # 更新答题卡
        answered_set = {i+1 for i, qq in enumerate([self._svc.get_question(j) for j in range(self._question_count)]) if qq and self._svc.get_answer(qq["id"])}
        marked_set = {i+1 for i, qq in enumerate([self._svc.get_question(j) for j in range(self._question_count)]) if qq and self._svc.is_marked(qq["id"])}
        self._answer_sheet.update_state(idx + 1, answered_set, marked_set)

    def _clear_options(self):
        for w in self._option_widgets:
            self._scroll_inner.removeWidget(w); w.deleteLater()
        self._option_widgets.clear()

    def _on_answer(self, letter: str):
        q = self._svc.get_question(self._current_idx)
        if q is None or self._svc.get_answer(q["id"]): return
        self._svc.record_answer(q["id"], letter)
        Toast.info(self, f"已选择 {letter}")
        self._show_question(self._current_idx)

    def _navigate(self, delta: int):
        new_idx = self._current_idx + delta
        if 0 <= new_idx < self._question_count:
            self._show_question(new_idx)

    def _jump_to(self, idx: int):
        if 0 <= idx < self._question_count:
            self._show_question(idx)

    def _on_mark(self):
        q = self._svc.get_question(self._current_idx)
        if q is None: return
        marked = self._svc.toggle_mark(q["id"])
        Toast.success(self, "★ 已标记") if marked else Toast.info(self, "☆ 取消标记")
        self._mark_btn.setText(f"{AppIcons.STAR_FILLED} 已标记" if marked else f"{AppIcons.STAR} 标记")
        self._mark_btn.setVariant(AppButton.PRIMARY if marked else AppButton.GHOST)
