"""
文件名：quiz_page.py
功能说明：答题界面 V2 — Question Card + 四选项统一按钮 + 底部导航栏
创建日期：2026-07-17
最后更新：2026-07-19 — V2 布局重构
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QScrollArea, QProgressBar,
)
from PyQt6.QtCore import Qt, pyqtSignal

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.donut_chart import DonutChart
from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts
from src.ui.icons import AppIcons


class QuizPage(QWidget):
    """答题界面 — 支持闯关模式 (chapter) 和复习模式 (review)"""

    # 信号：请求返回章节列表
    back_requested = pyqtSignal()
    # 信号：答题完成 (chapter_id, correct_count, total_count)
    quiz_finished = pyqtSignal(int, int, int)
    # 信号：复习完成 (correct_count, total_count)
    review_finished = pyqtSignal(int, int)

    def __init__(self, db=None, parent=None):
        super().__init__(parent)
        self._db = db
        self._questions = []
        self._current_idx = 0
        self._answers = {}        # {question_id: user_answer}
        self._results = {}        # {question_id: is_correct}
        self._chapter_id = None
        self._session_type = "chapter"  # 'chapter' | 'review'
        self._start_time = None
        self._option_widgets = []
        self._explanation_visible = False
        self._build_ui()

    # ═══════════════════════════════════════════════════
    # UI 构建
    # ═══════════════════════════════════════════════════

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # ── ① 顶部导航栏 ──────────────────────────────
        layout.addWidget(self._build_topbar())

        # ── ② 滚动区域 ─────────────────────────────────
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")

        self._content = QWidget()
        self._content.setStyleSheet("background: transparent;")
        self._content_layout = QVBoxLayout(self._content)
        self._content_layout.setContentsMargins(
            ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN,
            ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN
        )
        self._content_layout.setSpacing(ThemeDimens.ITEM_SPACING)

        # ── Question Card ──────────────────────────
        self._question_card = self._build_question_card()
        self._content_layout.addWidget(self._question_card)

        # ── Options ────────────────────────────────
        self._options_layout = QVBoxLayout()
        self._options_layout.setSpacing(10)
        self._content_layout.addLayout(self._options_layout)

        # ── Explanation Card ───────────────────────
        self._explanation_card = self._build_explanation_card()
        self._explanation_card.setVisible(False)
        self._content_layout.addWidget(self._explanation_card)

        self._content_layout.addStretch()
        scroll.setWidget(self._content)
        layout.addWidget(scroll, 1)

        # ── ③ 底部导航栏 ──────────────────────────────
        layout.addWidget(self._build_bottom_bar())

        # ── 结果卡片（初始隐藏）────────────────────────
        self._result_card = self._build_result_card()
        self._result_card.setVisible(False)
        layout.addWidget(self._result_card)

    # ═══════════════════════════════════════════════════
    # ① 顶部导航栏 — ← 返回 | 章节名 | 题号 | 进度
    # ═══════════════════════════════════════════════════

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

        # 返回按钮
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

        # 章节名称
        self._chapter_label = QLabel()
        self._chapter_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        hbox.addWidget(self._chapter_label)

        hbox.addStretch()

        # 题号
        self._topbar_question_num = QLabel()
        self._topbar_question_num.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
            f"padding-right: 12px;"
        )
        hbox.addWidget(self._topbar_question_num)

        # 迷你进度条
        self._topbar_progress = QProgressBar()
        self._topbar_progress.setFixedSize(100, 4)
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

    # ═══════════════════════════════════════════════════
    # Question Card — 大卡片包裹题干
    # ═══════════════════════════════════════════════════

    def _build_question_card(self) -> GlassCard:
        card = GlassCard()
        card.setObjectName("questionCard")
        card.setMinimumHeight(120)
        card.setStyleSheet(
            "QFrame#glassCard { background-color: rgba(255,255,255,0.72); }"
        )

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(28, 24, 28, 24)
        vbox.setSpacing(12)

        # 题目标签
        tag_row = QHBoxLayout()
        tag_row.setSpacing(8)

        tag = QLabel(f"  {AppIcons.QUESTION}  题目")
        tag.setFixedHeight(24)
        tag.setStyleSheet(
            f"background-color: {ThemeColors.PRIMARY_BG};"
            f"color: {ThemeColors.PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_XS}px;"
            f"font-weight: bold;"
            f"border-radius: 6px;"
            f"padding: 3px 10px;"
        )
        tag_row.addWidget(tag)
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

    # ═══════════════════════════════════════════════════
    # Explanation Card
    # ═══════════════════════════════════════════════════

    def _build_explanation_card(self) -> GlassCard:
        card = GlassCard()
        card.setStyleSheet(
            "QFrame#glassCard { background-color: rgba(255,255,255,0.50); }"
        )

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(20, 16, 20, 16)
        vbox.setSpacing(6)

        exp_header = QLabel(f"{AppIcons.EXPLAIN} 解析")
        exp_header.setStyleSheet(
            f"font-size: {ThemeFonts.SIZE_SM}px; font-weight: bold;"
            f"color: {ThemeColors.PRIMARY}; background: transparent;"
        )
        vbox.addWidget(exp_header)

        self._explanation_text = QLabel()
        self._explanation_text.setWordWrap(True)
        self._explanation_text.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_BODY}px;"
            f"background: transparent;"
        )
        vbox.addWidget(self._explanation_text)

        return card

    # ═══════════════════════════════════════════════════
    # ③ 底部导航栏 — 上一题 | 收藏 | 解析 | 下一题
    # ═══════════════════════════════════════════════════

    def _build_bottom_bar(self) -> QWidget:
        bar = QWidget()
        bar.setObjectName("quizBottomBar")
        bar.setFixedHeight(60)
        bar.setStyleSheet(
            f"QWidget#quizBottomBar {{"
            f"  background: {ThemeColors.TOPBAR_BG};"
            f"  border-top: 1px solid {ThemeColors.DIVIDER};"
            f"}}"
        )

        hbox = QHBoxLayout(bar)
        hbox.setContentsMargins(24, 0, 24, 0)
        hbox.setSpacing(12)

        # 上一题
        self._prev_btn = QPushButton(f"{AppIcons.BACK} 上一题")
        self._prev_btn.setObjectName("secondaryBtn")
        self._prev_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self._prev_btn.clicked.connect(self._on_prev)
        hbox.addWidget(self._prev_btn)

        hbox.addStretch()

        # 收藏（占位）
        self._bookmark_btn = QPushButton(f"{AppIcons.STAR} 收藏")
        self._bookmark_btn.setObjectName("secondaryBtn")
        self._bookmark_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self._bookmark_btn.clicked.connect(self._on_bookmark)
        hbox.addWidget(self._bookmark_btn)

        # 解析
        self._explanation_btn = QPushButton(f"{AppIcons.EXPLAIN} 解析")
        self._explanation_btn.setObjectName("secondaryBtn")
        self._explanation_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self._explanation_btn.clicked.connect(self._on_toggle_explanation)
        hbox.addWidget(self._explanation_btn)

        # 下一题
        self._next_btn = QPushButton(f"下一题 {AppIcons.NEXT}")
        self._next_btn.setObjectName("primaryBtn")
        self._next_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self._next_btn.clicked.connect(self._on_next)
        hbox.addWidget(self._next_btn)

        return bar

    # ═══════════════════════════════════════════════════
    # 结果卡片
    # ═══════════════════════════════════════════════════

    def _build_result_card(self) -> GlassCard:
        card = GlassCard()
        card.setStyleSheet("QFrame#glassCard { background-color: rgba(255,255,255,0.70); }")

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(32, 24, 32, 24)
        vbox.setSpacing(12)
        vbox.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self._result_title = QLabel("本关完成！")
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

        back_btn = QPushButton("返回章节列表")
        back_btn.setObjectName("secondaryBtn")
        back_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        back_btn.clicked.connect(self.back_requested.emit)
        btn_row.addWidget(back_btn)

        vbox.addLayout(btn_row)
        return card

    # ═══════════════════════════════════════════════════
    # 选项按钮
    # ═══════════════════════════════════════════════════

    def _build_option_button(self, letter: str) -> QPushButton:
        """构建单个选项卡片按钮"""
        btn = QPushButton()
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.setMinimumHeight(52)
        btn.setStyleSheet(self._option_style(letter, "default"))
        btn.clicked.connect(lambda: self._on_option_clicked(letter))
        return btn

    def _option_style(self, letter: str, state: str) -> str:
        """
        生成选项按钮样式。

        state: 'default' | 'selected_correct' | 'selected_wrong' | 'reveal_correct' | 'disabled'
        """
        base = (
            f"QPushButton {{"
            f"  text-align: left;"
            f"  padding: 14px 18px;"
            f"  font-size: {ThemeFonts.SIZE_BODY}px;"
            f"  border-radius: 12px;"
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
                f"background-color: {ThemeColors.SUCCESS_LIGHT};"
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
                f"background-color: {ThemeColors.SUCCESS_LIGHT};"
                f"border-color: {ThemeColors.SUCCESS};"
                f"color: {ThemeColors.TEXT_PRIMARY};"
                f"}}"
            )
        elif state == "disabled":
            base += (
                f"background-color: rgba(255,255,255,0.35);"
                f"border-color: rgba(0,0,0,0.04);"
                f"color: {ThemeColors.TEXT_HINT};"
                f"}}"
            )

        return base

    # ═══════════════════════════════════════════════════
    # 题目加载
    # ═══════════════════════════════════════════════════

    def load_chapter(self, chapter_id: int, chapter_name: str):
        """加载指定章节的题目并开始答题。"""
        if self._db is None:
            return

        self._chapter_id = chapter_id
        self._chapter_name = chapter_name
        self._session_type = "chapter"
        self._questions = self._db.get_questions_by_chapter(chapter_id)
        self._current_idx = 0
        self._answers = {}
        self._results = {}

        import datetime
        self._start_time = datetime.datetime.now()

        self._chapter_label.setText(chapter_name)

        # 隐藏结果卡片，显示答题内容
        self._result_card.setVisible(False)
        self._content.setVisible(True)
        self._prev_btn.setVisible(True)
        self._next_btn.setVisible(True)
        self._bookmark_btn.setVisible(True)
        self._explanation_btn.setVisible(True)

        if self._questions:
            self._show_question(0)
        else:
            self._stem_label.setText("该章节暂无题目。")
            self._clear_options()

    def load_questions(self, questions: list[dict], title: str = "复习模式"):
        """加载任意题目列表（复习模式）。"""
        self._chapter_id = None
        self._chapter_name = title
        self._session_type = "review"
        self._questions = questions
        self._current_idx = 0
        self._answers = {}
        self._results = {}

        import datetime
        self._start_time = datetime.datetime.now()

        self._chapter_label.setText(f"📌 {title}")

        # 隐藏结果卡片，显示答题内容
        self._result_card.setVisible(False)
        self._content.setVisible(True)
        self._prev_btn.setVisible(True)
        self._next_btn.setVisible(True)
        self._bookmark_btn.setVisible(True)
        self._explanation_btn.setVisible(True)

        if self._questions:
            self._show_question(0)
        else:
            self._stem_label.setText("暂无待复习题目。")
            self._clear_options()

    def _show_question(self, idx: int):
        """显示第 idx 道题目"""
        if idx < 0 or idx >= len(self._questions):
            return

        self._current_idx = idx
        q = self._questions[idx]
        qid = q["id"]

        # 更新进度
        total = len(self._questions)
        self._topbar_progress.setMaximum(total)
        self._topbar_progress.setValue(idx + 1)
        self._topbar_question_num.setText(f"第 {idx + 1} / {total} 题")

        # 题干
        self._stem_label.setText(q["question_text"])

        # 清空并重建选项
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
            btn.setText(f"  {letter}.  {text}")

            # 如果已答过，恢复状态
            if qid in self._answers:
                user_ans = self._answers[qid]
                correct = self._results.get(qid, False)
                correct_ans = q.get("_correct_answer", "")
                if letter == user_ans:
                    state = "selected_correct" if correct else "selected_wrong"
                elif letter in correct_ans:
                    state = "reveal_correct"
                else:
                    state = "disabled"
                btn.setStyleSheet(self._option_style(letter, state))
                btn.setEnabled(False)
                btn.setCursor(Qt.CursorShape.ArrowCursor)

            self._option_widgets.append(btn)
            self._options_layout.addWidget(btn)

        # 解析区域
        if qid in self._answers:
            self._show_explanation(q)
        else:
            self._explanation_card.setVisible(False)
            self._explanation_visible = False
            self._explanation_btn.setText(f"{AppIcons.EXPLAIN} 解析")

        # 导航按钮状态
        total = len(self._questions)
        self._prev_btn.setEnabled(idx > 0)
        if idx == total - 1:
            self._next_btn.setText(f"{AppIcons.CHECK} 完成")
        else:
            self._next_btn.setText(f"下一题 {AppIcons.NEXT}")

    def _clear_options(self):
        """清除选项控件"""
        while self._options_layout.count():
            item = self._options_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        self._option_widgets = []

    def _show_explanation(self, q: dict):
        """填充解析内容并显示"""
        exp = q.get("explanation", "")
        if exp:
            self._explanation_text.setText(exp)
            self._explanation_card.setVisible(True)
            self._explanation_visible = True
            self._explanation_btn.setText(f"{AppIcons.EXPLAIN} 收起解析")
        else:
            self._explanation_card.setVisible(False)
            self._explanation_visible = False
            self._explanation_btn.setText(f"{AppIcons.EXPLAIN} 解析")

    # ═══════════════════════════════════════════════════
    # 答题交互
    # ═══════════════════════════════════════════════════

    def _on_option_clicked(self, letter: str):
        """用户点击某个选项"""
        qid = self._questions[self._current_idx]["id"]
        if qid in self._answers:
            return  # 已答过

        # 获取正确答案
        correct_ans = self._db.check_answer(qid)
        self._questions[self._current_idx]["_correct_answer"] = correct_ans
        is_correct = (letter in correct_ans)

        # 记录答案
        self._answers[qid] = letter
        self._results[qid] = is_correct

        # 保存到数据库
        self._db.save_answer(qid, letter, 1 if is_correct else 0, self._session_type)

        # 错题/复习记录写入复习计划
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

        # 更新选项样式
        for i, (letter_i, _) in enumerate([
            ("A", ""), ("B", ""), ("C", ""), ("D", "")
        ]):
            if i >= len(self._option_widgets):
                break
            btn = self._option_widgets[i]
            if letter_i == letter:
                state = "selected_correct" if is_correct else "selected_wrong"
            elif letter_i in correct_ans:
                state = "reveal_correct"
            else:
                state = "disabled"
            btn.setStyleSheet(self._option_style(letter_i, state))
            btn.setEnabled(False)
            btn.setCursor(Qt.CursorShape.ArrowCursor)

        # 自动显示解析
        self._show_explanation(self._questions[self._current_idx])

    # ═══════════════════════════════════════════════════
    # 底部按钮交互
    # ═══════════════════════════════════════════════════

    def _on_prev(self):
        """上一题"""
        if self._current_idx > 0:
            self._show_question(self._current_idx - 1)

    def _on_next(self):
        """下一题 / 完成"""
        total = len(self._questions)
        if self._current_idx < total - 1:
            self._show_question(self._current_idx + 1)
        else:
            self._show_result()

    def _on_bookmark(self):
        """收藏按钮（占位）"""
        pass

    def _on_toggle_explanation(self):
        """切换解析显示/隐藏"""
        # 无解析内容时不操作
        qid = self._questions[self._current_idx]["id"]
        if qid not in self._answers:
            return
        exp = self._questions[self._current_idx].get("explanation", "")
        if not exp:
            return

        self._explanation_visible = not self._explanation_visible
        self._explanation_card.setVisible(self._explanation_visible)
        if self._explanation_visible:
            self._explanation_btn.setText("📖 收起解析")
        else:
            self._explanation_btn.setText(f"{AppIcons.EXPLAIN} 解析")

    # ═══════════════════════════════════════════════════
    # 结果展示
    # ═══════════════════════════════════════════════════

    def _show_result(self):
        """显示答题结果"""
        total = len(self._questions)
        correct = sum(1 for v in self._results.values() if v)

        # 隐藏答题内容
        self._content.setVisible(False)
        self._prev_btn.setVisible(False)
        self._next_btn.setVisible(False)
        self._bookmark_btn.setVisible(False)
        self._explanation_btn.setVisible(False)

        # 显示结果卡片
        rate = correct / total if total > 0 else 0.0
        self._result_donut.set_value(rate)
        self._result_detail.setText(
            f"答对 {correct} 题 / 共 {total} 题"
        )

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

        # 发射完成信号
        if self._session_type == "review":
            self.review_finished.emit(correct, total)
        else:
            self.quiz_finished.emit(self._chapter_id, correct, total)
