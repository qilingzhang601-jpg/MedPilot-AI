"""
SubjectBar — 科目胶囊筛选栏
创建日期：2026-07-21
"""

from PyQt6.QtWidgets import QWidget, QHBoxLayout, QPushButton
from PyQt6.QtCore import Qt, pyqtSignal

from src.ui.icons import AppIcons


class SubjectBar(QWidget):
    """水平科目胶囊按钮行 — 点击切换科目"""

    subject_selected = pyqtSignal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("background: transparent;")
        self._layout = QHBoxLayout(self)
        self._layout.setContentsMargins(0, 0, 0, 0)
        self._layout.setSpacing(12)
        self._layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self._buttons: list[QPushButton] = []

    def set_subjects(self, subjects: list[dict]):
        self._clear()
        for s in subjects:
            btn = QPushButton(f"{s.get('icon', AppIcons.BOOK)}  {s['name']}")
            btn.setObjectName("subjectPill")
            btn.setCheckable(True)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda checked, sid=s["id"]: self.subject_selected.emit(sid))
            self._buttons.append(btn)
            self._layout.addWidget(btn)
        if self._buttons:
            self._buttons[0].setChecked(True)

    def _clear(self):
        while self._layout.count():
            item = self._layout.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        self._buttons.clear()
