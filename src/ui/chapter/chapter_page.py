"""
ChapterPage — 学习中心控制器（~170行）
创建日期：2026-06-10 / 重构：2026-07-21
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QScrollArea, QStackedWidget,
)
from PyQt6.QtCore import Qt

from src.ui.chapter.widgets.subject_bar import SubjectBar
from src.ui.chapter.widgets.chapter_card import ChapterCard
from src.ui.chapter.widgets.recommend_card import RecommendCard
from src.ui.chapter.widgets.recent_study import RecentStudy
from src.ui.widgets.section_title import SectionTitle
from src.ui.widgets.page_transition import PageTransition
from src.ui.quiz import QuizPage
from src.ui.theme import ThemeDimens, ThemeFonts, ThemeColors
from src.ui.icons import AppIcons
from src.services.home_service import HomeService


class ChapterPage(QWidget):
    """Learning Center — 控制器：布局 + 数据协调"""

    COLS = 3

    def __init__(self, db=None, parent=None):
        super().__init__(parent)
        self._db = db
        self._svc = HomeService(db)
        self._current_subject_id = None
        self._chapters_data: list[dict] = []
        self._chapter_cards: list[ChapterCard] = []
        self._build_ui()
        self._wire_signals()

    # ═══════════════════════════════════════════════════════
    # Build
    # ═══════════════════════════════════════════════════════

    def _build_ui(self):
        root = QVBoxLayout(self); root.setContentsMargins(0, 0, 0, 0); root.setSpacing(0)
        self._stack = QStackedWidget(); self._stack.setStyleSheet("background: transparent;")
        root.addWidget(self._stack, 1)

        # Page 0: list
        self._list_page = QWidget(); self._list_page.setStyleSheet("background: transparent;")
        self._build_list_page()
        self._stack.addWidget(self._list_page)

        # Page 1: quiz
        self._quiz_page = QuizPage(db=self._db)
        self._stack.addWidget(self._quiz_page)

        self._transition = PageTransition(self._stack)

    def _build_list_page(self):
        layout = QVBoxLayout(self._list_page)
        layout.setContentsMargins(ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN,
                                   ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN)
        layout.setSpacing(ThemeDimens.SECTION_SPACING); layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        # Title
        layout.addWidget(self._build_page_title())

        # Recommend
        self._recommend_card = RecommendCard()
        layout.addWidget(self._recommend_card)

        # Subject bar
        layout.addWidget(SectionTitle("全部科目", AppIcons.BOOK))
        self._subject_bar = SubjectBar()
        layout.addWidget(self._subject_bar)

        # Chapter grid
        scroll = QScrollArea(); scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")
        self._chapter_container = QWidget(); self._chapter_container.setStyleSheet("background: transparent;")
        self._chapter_grid = QGridLayout(self._chapter_container)
        self._chapter_grid.setContentsMargins(0, 0, 0, 0)
        self._chapter_grid.setSpacing(ThemeDimens.ITEM_SPACING)
        self._chapter_grid.setAlignment(Qt.AlignmentFlag.AlignTop)
        scroll.setWidget(self._chapter_container)
        layout.addWidget(scroll, 1)

        # Recent
        self._recent_card = RecentStudy()
        layout.addWidget(self._recent_card)

        # Empty state
        self._empty_label = QLabel("请先在「导入题库」中导入题目，即可开始闯关练习。")
        self._empty_label.setObjectName("placeholderDesc")
        self._empty_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._empty_label.setVisible(False)
        layout.addWidget(self._empty_label)

    def _build_page_title(self) -> QWidget:
        w = QWidget(); w.setStyleSheet("background: transparent;")
        hbox = QHBoxLayout(w); hbox.setContentsMargins(0, 0, 0, 0); hbox.setSpacing(12)
        icon = QLabel(AppIcons.LEARNING); icon.setStyleSheet("font-size: 28px; background: transparent;"); hbox.addWidget(icon)
        title = QLabel("学习中心"); title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY}; font-size: {ThemeFonts.SIZE_XXL}px;"
            f"font-weight: bold; background: transparent;"); hbox.addWidget(title)
        hbox.addStretch()
        return w

    # ═══════════════════════════════════════════════════════
    # Signals
    # ═══════════════════════════════════════════════════════

    def _wire_signals(self):
        self._quiz_page.back_requested.connect(self._on_back_from_quiz)
        self._quiz_page.quiz_finished.connect(self._on_quiz_finished)
        self._recommend_card.start_clicked.connect(self._start_quiz)
        self._subject_bar.subject_selected.connect(self._on_subject_selected)

    # ═══════════════════════════════════════════════════════
    # Data
    # ═══════════════════════════════════════════════════════

    def refresh_data(self):
        if not self._svc: return
        subjects = self._svc.get_subjects()
        self._subject_bar.set_subjects(subjects)
        if subjects:
            self._on_subject_selected(subjects[0]["id"])

    def _on_subject_selected(self, subject_id: int):
        self._current_subject_id = subject_id
        if not self._svc: return
        chapters = self._svc.get_chapters(subject_id)
        self._chapters_data = chapters
        self._build_chapter_cards(chapters)
        recommended = HomeService.recommend_chapter(chapters)
        if recommended:
            self._recommend_card.set_chapter(recommended["id"], recommended["name"])

    # ═══════════════════════════════════════════════════════
    # Chapter cards
    # ═══════════════════════════════════════════════════════

    def _build_chapter_cards(self, chapters: list[dict]):
        self._clear_chapters()
        if not chapters: self._empty_label.setVisible(True); return
        self._empty_label.setVisible(False)
        status = self._calc_unlock_status(chapters)

        for idx, ch in enumerate(chapters):
            card = ChapterCard()
            card.set_chapter(ch, is_locked=not status.get(ch["id"], True))
            card.start_clicked.connect(self._start_quiz)
            self._chapter_cards.append(card)
            row, col = divmod(idx, self.COLS)
            self._chapter_grid.addWidget(card, row, col)
        for c in range(self.COLS):
            self._chapter_grid.setColumnStretch(c, 1)

    def _clear_chapters(self):
        while self._chapter_grid.count():
            item = self._chapter_grid.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        self._chapter_cards.clear()

    def _calc_unlock_status(self, chapters: list[dict]) -> dict:
        status = {}; prev_rate = 1.0
        for i, ch in enumerate(chapters):
            if i == 0: status[ch["id"]] = True
            else: status[ch["id"]] = prev_rate >= ch.get("unlock_threshold", 0.6)
            prev_rate = ch.get("correct_rate", 0.0)
        return status

    # ═══════════════════════════════════════════════════════
    # Quiz flow
    # ═══════════════════════════════════════════════════════

    def _start_quiz(self, chapter_id: int, chapter_name: str):
        self._quiz_page.load_chapter(chapter_id, chapter_name)
        self._transition.slide_left_to(1)

    def _on_back_from_quiz(self):
        self._transition.slide_right_to(0)
        self.refresh_data()

    def _on_quiz_finished(self, chapter_id: int, correct: int, total: int):
        pass
