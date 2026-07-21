"""
QuizPage — 答题控制器（~180行）
创建日期：2026-07-17 / 重构：2026-07-21
"""

import datetime

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QScrollArea, QGraphicsOpacityEffect,
)
from PyQt6.QtCore import Qt, pyqtSignal, QPropertyAnimation, QEasingCurve, QRect, QParallelAnimationGroup

from src.ui.quiz.widgets.question_card import QuestionCard
from src.ui.quiz.widgets.option_button import OptionButton
from src.ui.quiz.widgets.explanation_card import ExplanationCard
from src.ui.quiz.widgets.quiz_bottom_bar import QuizBottomBar
from src.ui.quiz.widgets.progress_header import ProgressHeader
from src.ui.quiz.widgets.result_card import ResultCard
from src.ui.widgets.toast import Toast
from src.ui.theme import ThemeDimens
from src.ui.design_system import Spacing, Duration
from src.ui.icons import AppIcons
from src.services.quiz_service import QuizService


class QuizPage(QWidget):
    back_requested  = pyqtSignal()
    quiz_finished   = pyqtSignal(int, int, int)
    review_finished = pyqtSignal(int, int)

    def __init__(self, db=None, parent=None):
        super().__init__(parent)
        self._svc = QuizService(db)
        self._questions: list[dict] = []
        self._current_idx = 0
        self._answers: dict = {}
        self._results: dict = {}
        self._chapter_id = None; self._chapter_name = ""
        self._session_type = "chapter"
        self._start_time = None

        self._build_ui()
        self._wire_signals()

    def _build_ui(self):
        layout = QVBoxLayout(self); layout.setContentsMargins(0,0,0,0); layout.setSpacing(0)
        self._header = ProgressHeader(); layout.addWidget(self._header)
        self._question_card = QuestionCard(); layout.addWidget(self._question_card)
        scroll = QScrollArea(); scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")
        sc = QWidget(); sc.setStyleSheet("background: transparent;")
        self._scroll_layout = QVBoxLayout(sc)
        self._scroll_layout.setContentsMargins(ThemeDimens.PAGE_MARGIN, 0, ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN)
        self._scroll_layout.setSpacing(Spacing.MD)
        self._options_layout = QVBoxLayout(); self._options_layout.setSpacing(10)
        self._scroll_layout.addLayout(self._options_layout)
        self._explanation_card = ExplanationCard()
        self._scroll_layout.addWidget(self._explanation_card); self._scroll_layout.addStretch()
        scroll.setWidget(sc); layout.addWidget(sc, 1)
        self._bottom_bar = QuizBottomBar(); layout.addWidget(self._bottom_bar)
        self._result_card = ResultCard(); layout.addWidget(self._result_card)
        self._option_widgets: list[OptionButton] = []

    def _wire_signals(self):
        self._header.back_clicked.connect(self.back_requested.emit)
        self._bottom_bar.prev_clicked.connect(self._on_prev)
        self._bottom_bar.next_clicked.connect(self._on_next)
        self._bottom_bar.bookmark_clicked.connect(self._on_bookmark)
        self._bottom_bar.explanation_clicked.connect(self._on_toggle_explanation)
        self._result_card.back_clicked.connect(self.back_requested.emit)

    def load_chapter(self, chapter_id: int, chapter_name: str):
        self._chapter_id = chapter_id; self._chapter_name = chapter_name
        self._session_type = "chapter"
        self._questions = self._svc.start_session(chapter_id)
        self._reset(chapter_name)

    def load_questions(self, questions: list[dict], title: str = "复习模式"):
        self._chapter_id = None; self._chapter_name = title
        self._session_type = "review"
        self._questions = questions
        self._reset(f"📌 {title}")

    def _reset(self, title: str):
        self._current_idx = 0; self._answers = {}; self._results = {}
        self._start_time = datetime.datetime.now()
        self._header.set_chapter(title)
        self._result_card.setVisible(False)
        for w in [self._question_card, self._bottom_bar]: w.setVisible(True)
        if self._questions: self._show_question(0)
        else: self._question_card.set_question("暂无题目。"); self._clear_options()

    def _show_question(self, idx: int):
        if idx < 0 or idx >= len(self._questions): return
        self._current_idx = idx; q = self._questions[idx]; qid = q["id"]; total = len(self._questions)
        self._header.set_progress(idx + 1, total)
        self._question_card.set_question(q["question_text"])
        self._question_card.set_bookmarked(self._svc.is_bookmarked(qid))
        self._clear_options()
        for letter, text in [("A", q.get("option_a","")), ("B", q.get("option_b","")),
                             ("C", q.get("option_c","")), ("D", q.get("option_d",""))]:
            if not text: continue
            btn = OptionButton(letter); btn.set_option_text(text)
            btn.clicked.connect(lambda checked, l=letter: self._on_option_clicked(l))
            if qid in self._answers:
                btn.set_state(self._btn_state(letter, q), self._btn_prefix(letter, q))
            self._option_widgets.append(btn); self._options_layout.addWidget(btn)
        self._explanation_card.setVisible(qid in self._answers and bool(q.get("explanation","")))
        self._bottom_bar.set_prev_enabled(idx > 0)
        self._bottom_bar.set_is_last(idx == total - 1)
        self._bottom_bar.set_bookmarked(self._svc.is_bookmarked(qid))
        self._update_accuracy()

    def _btn_state(self, l, q):
        c = q.get("_correct_answer",""); u = self._answers.get(q["id"])
        return OptionButton.SELECTED_CORRECT if (l==u and self._results.get(q["id"])) else \
               OptionButton.SELECTED_WRONG if (l==u) else \
               OptionButton.REVEAL_CORRECT if l in c else OptionButton.DIMMED

    def _btn_prefix(self, l, q):
        s = self._btn_state(l,q)
        return "✅ " if s==OptionButton.SELECTED_CORRECT else ("❌ " if s==OptionButton.SELECTED_WRONG else ("✓ " if s==OptionButton.REVEAL_CORRECT else ""))

    def _clear_options(self):
        while self._options_layout.count():
            item = self._options_layout.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        self._option_widgets.clear()

    def _on_option_clicked(self, letter: str):
        q = self._questions[self._current_idx]; qid = q["id"]
        if qid in self._answers: return
        result = self._svc.submit_answer(qid, letter, self._session_type)
        if not result["ok"]: return
        correct_ans = result["data"]["correct_answer"]; is_correct = result["data"]["is_correct"]
        q["_correct_answer"] = correct_ans
        self._answers[qid] = letter; self._results[qid] = is_correct
        opts = {ch: q.get(f"option_{ch.lower()}","") for ch in ["A","B","C","D"]}
        for btn in self._option_widgets:
            s = self._btn_state(btn.letter, q); p = self._btn_prefix(btn.letter, q)
            btn.set_state(s, ""); btn.setText(f"  {p}{btn.letter}.  {opts.get(btn.letter, '')}")
            if btn.letter == letter: btn.animate_scale()
        self._explanation_card.show_explanation(q, self._chapter_name, letter)
        self._update_accuracy()

    def _on_prev(self):
        if self._current_idx > 0: self._show_question(self._current_idx - 1); self._animate_overlay("right")
    def _on_next(self):
        if self._current_idx < len(self._questions) - 1: self._show_question(self._current_idx + 1); self._animate_overlay("left")
        else: self._show_result()

    def _animate_overlay(self, direction: str):
        pixmap = self._question_card.grab(); overlay = QLabel(self); overlay.setPixmap(pixmap)
        overlay.setGeometry(self._question_card.geometry()); overlay.setStyleSheet("background: transparent;"); overlay.show(); overlay.raise_()
        op = QGraphicsOpacityEffect(overlay); op.setOpacity(1.0); overlay.setGraphicsEffect(op)
        w = overlay.width(); end = QRect(-w//4,0,w,overlay.height()) if direction=="left" else QRect(w//4,0,w,overlay.height())
        pa = QPropertyAnimation(overlay, b"geometry"); pa.setDuration(Duration.NORMAL)
        pa.setStartValue(QRect(0,0,w,overlay.height())); pa.setEndValue(end); pa.setEasingCurve(QEasingCurve.Type.InOutCubic)
        fa = QPropertyAnimation(op, b"opacity"); fa.setDuration(Duration.NORMAL)
        fa.setStartValue(1.0); fa.setEndValue(0.0); fa.setEasingCurve(QEasingCurve.Type.InCubic)
        g = QParallelAnimationGroup(); g.addAnimation(pa); g.addAnimation(fa)
        g.finished.connect(overlay.deleteLater); g.start()

    def _on_bookmark(self):
        if not self._questions: return
        qid = self._questions[self._current_idx]["id"]
        added = self._svc.toggle_bookmark(qid)
        Toast.success(self.window(), "★ 已加入收藏") if added else Toast.info(self.window(), "☆ 已取消收藏")
        self._bottom_bar.set_bookmarked(added); self._question_card.set_bookmarked(added)

    def _on_toggle_explanation(self):
        q = self._questions[self._current_idx]
        if q["id"] not in self._answers or not q.get("explanation",""): return
        self._explanation_card.setVisible(not self._explanation_card.isVisible())

    def _update_accuracy(self):
        c, t = self._svc.get_score()
        self._bottom_bar.set_accuracy(c, t) if t else self._bottom_bar.set_accuracy(0, 0)

    def _show_result(self):
        correct, total = self._svc.get_score()
        for w in [self._question_card, self._bottom_bar]: w.setVisible(False)
        self._clear_options(); self._explanation_card.setVisible(False)
        self._result_card.show_result(correct, total, self._session_type)
        if self._session_type == "review": self.review_finished.emit(correct, total)
        else: self.quiz_finished.emit(self._chapter_id, correct, total)
