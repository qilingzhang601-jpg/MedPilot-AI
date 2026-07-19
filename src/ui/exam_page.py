"""
文件名：exam_page.py
功能说明：模拟考试页 — 占位符（视觉翻新版）
创建日期：2026-06-10
最后更新：2026-07-17 — GlassCard 包装
"""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt

from src.ui.widgets.glass_card import GlassCard


class ExamPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        card = GlassCard()
        card.setFixedSize(400, 240)
        card.setStyleSheet("QFrame#glassCard { background-color: rgba(255,255,255,0.45); }")

        vbox = QVBoxLayout(card)
        vbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vbox.setSpacing(8)

        icon = QLabel("📝")
        icon.setObjectName("placeholderIcon")
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title = QLabel("模拟考试")
        title.setObjectName("placeholderTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        desc = QLabel("计时模拟考试功能将在后续版本中开放。")
        desc.setObjectName("placeholderDesc")
        desc.setAlignment(Qt.AlignmentFlag.AlignCenter)

        vbox.addWidget(icon)
        vbox.addWidget(title)
        vbox.addWidget(desc)

        layout.addWidget(card)
