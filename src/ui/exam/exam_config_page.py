"""
ExamConfigPage — 考试配置页（科目 / 题数 / 时长）
创建日期：2026-07-21
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QSlider, QPushButton,
)
from PyQt6.QtCore import Qt, pyqtSignal

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.app_button import AppButton
from src.ui.widgets.section_title import SectionTitle
from src.ui.theme import ThemeColors, ThemeFonts
from src.ui.design_system import Spacing, Radius
from src.ui.icons import AppIcons


class ExamConfigPage(QWidget):
    """考试配置 — 科目胶囊 + 题数滑块 + 时长滑块 + 开始按钮"""

    start_clicked = pyqtSignal(int, int, int)  # subject_id, count, minutes

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("background: transparent;")
        self._selected_subject_id: int | None = None
        self._subject_btns: list[QPushButton] = []
        self._build()

    def _build(self):
        root = QVBoxLayout(self); root.setContentsMargins(0, 0, 0, 0); root.setSpacing(Spacing.SECTION)

        root.addWidget(SectionTitle("选择科目", AppIcons.BOOK))
        self._subject_row = QVBoxLayout(); self._subject_row.setSpacing(8)
        root.addLayout(self._subject_row)

        # 题数
        self._count_card = self._slider_card("题目数量", "20 题", 5, 100, 20, ThemeColors.PRIMARY)
        root.addWidget(self._count_card)

        # 时长
        self._time_card = self._slider_card("考试时长", "30 分钟", 5, 180, 30, ThemeColors.AI_INDIGO)
        root.addWidget(self._time_card)

        self._start_btn = AppButton("开始考试", variant=AppButton.PRIMARY)
        self._start_btn.clicked.connect(self._emit_start); self._start_btn.setEnabled(False)
        root.addWidget(self._start_btn)
        root.addStretch()

    def _slider_card(self, title: str, default_label: str,
                     lo: int, hi: int, val: int, accent: str) -> GlassCard:
        card = GlassCard()
        c = QVBoxLayout(card); c.setContentsMargins(20, 16, 20, 16); c.setSpacing(8)
        c.addWidget(QLabel(title))
        lbl = QLabel(default_label)
        lbl.setStyleSheet(f"color: {accent}; font-size: {ThemeFonts.SIZE_XXL}px; font-weight: bold; background: transparent;")
        c.addWidget(lbl)
        slider = QSlider(Qt.Orientation.Horizontal)
        slider.setRange(lo, hi); slider.setValue(val); slider.setTickInterval(5)
        slider.setStyleSheet(
            f"QSlider::groove:horizontal {{ height:6px; background:{ThemeColors.GRAY_200}; border-radius:3px; }}"
            f"QSlider::handle:horizontal {{ width:18px; margin:-6px 0; background:{accent}; border-radius:9px; }}"
            f"QSlider::sub-page:horizontal {{ background:{accent}; border-radius:3px; }}")
        c.addWidget(slider)
        card._slider = slider; card._label = lbl
        return card

    def set_subjects(self, subjects: list[dict]):
        while self._subject_row.count():
            item = self._subject_row.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        self._subject_btns.clear()
        for s in subjects:
            btn = QPushButton(f"{s.get('icon', AppIcons.BOOK)}  {s['name']} ({s['question_count']}题)")
            btn.setObjectName("subjectPill"); btn.setCheckable(True)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda checked, sid=s["id"], qc=s["question_count"]: self._on_select(sid, qc))
            self._subject_btns.append(btn); self._subject_row.addWidget(btn)

    def _on_select(self, sid: int, max_q: int):
        self._selected_subject_id = sid
        for b in self._subject_btns: b.setChecked(False)
        self.sender().setChecked(True)
        self._count_card._slider.setMaximum(min(100, max_q))
        self._count_card._slider.setValue(min(20, max_q))
        self._start_btn.setEnabled(True)

    def _emit_start(self):
        if self._selected_subject_id is None: return
        self.start_clicked.emit(
            self._selected_subject_id,
            self._count_card._slider.value(),
            self._time_card._slider.value(),
        )
