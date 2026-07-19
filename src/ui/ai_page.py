"""
文件名：ai_page.py
功能说明：AI 学习中心页面 — 学习计划 / 学习分析 / AI 问答
创建日期：2026-07-19
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QScrollArea,
)
from PyQt6.QtCore import Qt

from src.ui.widgets.glass_card import GlassCard
from src.ui.widgets.app_button import AppButton
from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts
from src.ui.icons import AppIcons


class AIPage(QWidget):
    """AI 学习中心页面"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._build_ui()

    # ═══════════════════════════════════════════════════
    # UI 构建
    # ═══════════════════════════════════════════════════

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ── 滚动区域 ──────────────────────────────────
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")

        content = QWidget()
        content.setStyleSheet("background: transparent;")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(
            ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN,
            ThemeDimens.PAGE_MARGIN, ThemeDimens.PAGE_MARGIN,
        )
        content_layout.setSpacing(ThemeDimens.SECTION_SPACING)

        # ── ① 页面标题 ────────────────────────────────
        content_layout.addWidget(self._build_title())

        # ── ② 今日学习计划 ────────────────────────────
        content_layout.addWidget(self._build_study_plan())

        # ── ③ AI 学习分析 ─────────────────────────────
        content_layout.addWidget(self._build_ai_analysis())

        # ── ④ AI 问答 ─────────────────────────────────
        content_layout.addWidget(self._build_ai_qa())

        content_layout.addStretch()
        scroll.setWidget(content)
        root.addWidget(scroll)

    # ═══════════════════════════════════════════════════
    # ① 页面标题
    # ═══════════════════════════════════════════════════

    def _build_title(self) -> QWidget:
        container = QWidget()
        container.setStyleSheet("background: transparent;")

        hbox = QHBoxLayout(container)
        hbox.setContentsMargins(0, 0, 0, 0)
        hbox.setSpacing(12)

        icon = QLabel(AppIcons.AI)
        icon.setStyleSheet("font-size: 28px; background: transparent;")
        hbox.addWidget(icon)

        title = QLabel("AI 学习中心")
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
    # ② 今日学习计划
    # ═══════════════════════════════════════════════════

    def _build_study_plan(self) -> GlassCard:
        card = GlassCard()

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(24, 20, 24, 20)
        vbox.setSpacing(12)

        # 标题
        header = self._card_header(AppIcons.TARGET, "今日学习计划")
        vbox.addLayout(header)

        # 计划条目
        items = [
            (AppIcons.BOOK,    "病理学",     "预计 25 分钟"),
            (AppIcons.BOOK,    "生理学",     "预计 20 分钟"),
            (AppIcons.REFRESH, "错题复习",   "12 题待复习"),
        ]
        for icon, name, meta in items:
            vbox.addWidget(self._plan_item(icon, name, meta))

        return card

    # ═══════════════════════════════════════════════════
    # ③ AI 学习分析
    # ═══════════════════════════════════════════════════

    def _build_ai_analysis(self) -> GlassCard:
        card = GlassCard()

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(24, 20, 24, 20)
        vbox.setSpacing(14)

        # 标题
        header = self._card_header(AppIcons.AI_BRAIN, "AI 学习分析")
        vbox.addLayout(header)

        # AI Score
        score_row = QHBoxLayout()
        score_row.setSpacing(8)

        score_label = QLabel("AI Score")
        score_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        score_row.addWidget(score_label)

        score_value = QLabel("78")
        score_value.setStyleSheet(
            f"color: {ThemeColors.AI_BLUE};"
            f"font-size: {ThemeFonts.SIZE_STAT}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        score_row.addWidget(score_value)
        score_row.addStretch()

        # AI 角标
        badge = QLabel("AI")
        badge.setStyleSheet(
            f"background-color: {ThemeColors.AI_BLUE}22;"
            f"color: {ThemeColors.AI_BLUE};"
            f"font-size: {ThemeFonts.SIZE_XS}px;"
            f"font-weight: bold;"
            f"border-radius: 4px;"
            f"padding: 2px 6px;"
        )
        score_row.addWidget(badge)
        vbox.addLayout(score_row)

        # 薄弱章节
        weak_label = QLabel("薄弱章节")
        weak_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        vbox.addWidget(weak_label)

        weak_tags = QHBoxLayout()
        weak_tags.setSpacing(8)
        for tag_text in ["呼吸系统", "消化系统", "内分泌"]:
            tag = QLabel(tag_text)
            tag.setStyleSheet(
                f"background-color: {ThemeColors.ERROR_LIGHT};"
                f"color: {ThemeColors.ERROR};"
                f"font-size: {ThemeFonts.SIZE_XS}px;"
                f"font-weight: bold;"
                f"border-radius: 6px;"
                f"padding: 4px 10px;"
            )
            weak_tags.addWidget(tag)
        weak_tags.addStretch()
        vbox.addLayout(weak_tags)

        # 学习建议
        tip_label = QLabel("学习建议")
        tip_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        vbox.addWidget(tip_label)

        tip = QLabel("建议优先复习呼吸系统章节，完成后\n挑战内分泌系统新题巩固知识点。")
        tip.setWordWrap(True)
        tip.setStyleSheet(
            f"color: {ThemeColors.AI_INDIGO};"
            f"font-size: {ThemeFonts.SIZE_BODY}px;"
            f"background: transparent;"
            f"line-height: 1.6;"
        )
        vbox.addWidget(tip)

        return card

    # ═══════════════════════════════════════════════════
    # ④ AI 问答
    # ═══════════════════════════════════════════════════

    def _build_ai_qa(self) -> GlassCard:
        card = GlassCard()

        vbox = QVBoxLayout(card)
        vbox.setContentsMargins(24, 20, 24, 20)
        vbox.setSpacing(12)

        # 标题
        header = self._card_header(AppIcons.AI_CHAT, "AI 问答")
        vbox.addLayout(header)

        # 提示文字
        hint = QLabel("向 AI 提问医学问题，获取即时解答")
        hint.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        vbox.addWidget(hint)

        # 输入行
        input_row = QHBoxLayout()
        input_row.setSpacing(12)

        self._qa_input = QLineEdit()
        self._qa_input.setPlaceholderText("输入你的问题，例如：慢性支气管炎的诊断标准？")
        self._qa_input.setMinimumHeight(40)
        self._qa_input.setStyleSheet(
            f"QLineEdit {{"
            f"  background-color: {ThemeColors.SURFACE_WHITE};"
            f"  color: {ThemeColors.TEXT_PRIMARY};"
            f"  border: 1px solid rgba(0,0,0,0.08);"
            f"  border-radius: 10px;"
            f"  padding: 8px 14px;"
            f"  font-size: {ThemeFonts.SIZE_BODY}px;"
            f"}}"
            f"QLineEdit:focus {{"
            f"  border-color: {ThemeColors.AI_INDIGO};"
            f"}}"
            f"QLineEdit::placeholder {{"
            f"  color: {ThemeColors.TEXT_HINT};"
            f"}}"
        )
        input_row.addWidget(self._qa_input, 1)

        send_btn = AppButton("发送", variant=AppButton.PRIMARY)
        input_row.addWidget(send_btn)

        vbox.addLayout(input_row)

        return card

    # ═══════════════════════════════════════════════════
    # 工具方法
    # ═══════════════════════════════════════════════════

    def _card_header(self, icon: str, title: str) -> QHBoxLayout:
        """构建卡片标题行：图标 + 标题"""
        row = QHBoxLayout()
        row.setSpacing(8)

        icon_label = QLabel(icon)
        icon_label.setStyleSheet("font-size: 18px; background: transparent;")
        row.addWidget(icon_label)

        title_label = QLabel(title)
        title_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        row.addWidget(title_label)
        row.addStretch()

        return row

    def _plan_item(self, icon: str, name: str, meta: str) -> QWidget:
        """构建学习计划条目：图标 + 科目名 + 元信息"""
        item = QWidget()
        item.setStyleSheet(
            f"QWidget {{"
            f"  background-color: {ThemeColors.GRAY_100};"
            f"  border-radius: 10px;"
            f"}}"
        )

        row = QHBoxLayout(item)
        row.setContentsMargins(14, 12, 14, 12)
        row.setSpacing(12)

        icon_label = QLabel(icon)
        icon_label.setStyleSheet("font-size: 18px; background: transparent;")
        row.addWidget(icon_label)

        name_label = QLabel(name)
        name_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_BODY}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        row.addWidget(name_label)

        row.addStretch()

        meta_label = QLabel(meta)
        meta_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        row.addWidget(meta_label)

        return item
