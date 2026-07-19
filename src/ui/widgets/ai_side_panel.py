"""
文件名：ai_side_panel.py
功能说明：AISidePanel — 答题页面右侧 AI 辅助面板（知识点/易错率/AI提示/相关章节/相似题）
创建日期：2026-07-19
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QFrame, QScrollArea,
)
from PyQt6.QtCore import Qt

from src.ui.theme import ThemeColors, ThemeFonts, ThemeDimens
from src.ui.icons import AppIcons


class AISidePanel(QWidget):
    """
    答题页面右侧 AI 辅助面板。

    布局：
        ┌──────────────────────────┐
        │  🤖 AI                   │
        ├──────────────────────────┤
        │  📚 知识点                │
        │  （占位）                 │
        ├──────────────────────────┤
        │  ⚠️ 易错率                │
        │  68%                     │
        ├──────────────────────────┤
        │  💡 AI提示               │
        │  （占位）                 │
        ├──────────────────────────┤
        │  📂 相关章节              │
        │  （占位）                 │
        ├──────────────────────────┤
        │  🔗 相似题               │
        │  （占位）                 │
        └──────────────────────────┘

    用法：
        panel = AISidePanel()
        panel.setErrorRate(68)
    """

    PANEL_WIDTH = 320

    def __init__(self, parent: QWidget = None):
        super().__init__(parent)
        self.setObjectName("aiSidePanel")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedWidth(self.PANEL_WIDTH)

        self._build()
        self._apply_style()

    # ═══════════════════════════════════════════════════
    # 面板外观
    # ═══════════════════════════════════════════════════

    def _apply_style(self):
        self.setStyleSheet(
            f"QWidget#aiSidePanel {{"
            f"  background-color: {ThemeColors.TOPBAR_BG};"
            f"  border-left: 1px solid {ThemeColors.DIVIDER};"
            f"}}"
        )

    # ═══════════════════════════════════════════════════
    # 布局骨架
    # ═══════════════════════════════════════════════════

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ── 滚动区域 ──────────────────────────────────
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")

        content = QWidget()
        content.setStyleSheet("background: transparent;")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(20, 20, 20, 20)
        content_layout.setSpacing(0)

        # ── ① AI 标题 ────────────────────────────────
        content_layout.addWidget(self._build_header())

        # ── ② 知识点 ─────────────────────────────────
        content_layout.addWidget(self._build_divider())
        content_layout.addWidget(self._build_knowledge_points())

        # ── ③ 易错率 ─────────────────────────────────
        content_layout.addWidget(self._build_divider())
        content_layout.addWidget(self._build_error_rate())

        # ── ④ AI 提示 ────────────────────────────────
        content_layout.addWidget(self._build_divider())
        content_layout.addWidget(self._build_ai_tips())

        # ── ⑤ 相关章节 ───────────────────────────────
        content_layout.addWidget(self._build_divider())
        content_layout.addWidget(self._build_related_chapters())

        # ── ⑥ 相似题 ─────────────────────────────────
        content_layout.addWidget(self._build_divider())
        content_layout.addWidget(self._build_similar_questions())

        content_layout.addStretch()
        scroll.setWidget(content)
        root.addWidget(scroll)

    # ═══════════════════════════════════════════════════
    # ① AI 标题
    # ═══════════════════════════════════════════════════

    def _build_header(self) -> QWidget:
        container = QWidget()
        container.setStyleSheet("background: transparent;")

        hbox = QHBoxLayout(container)
        hbox.setContentsMargins(0, 0, 0, 0)
        hbox.setSpacing(10)

        icon = QLabel(AppIcons.AI)
        icon.setStyleSheet("font-size: 20px; background: transparent;")
        hbox.addWidget(icon)

        title = QLabel("AI")
        title.setStyleSheet(
            f"color: {ThemeColors.AI_INDIGO};"
            f"font-size: {ThemeFonts.SIZE_XL}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        hbox.addWidget(title)

        hbox.addStretch()

        # AI 角标
        badge = QLabel("BETA")
        badge.setStyleSheet(
            f"background-color: {ThemeColors.AI_INDIGO}18;"
            f"color: {ThemeColors.AI_INDIGO};"
            f"font-size: {ThemeFonts.SIZE_XS - 1}px;"
            f"font-weight: bold;"
            f"border-radius: 4px;"
            f"padding: 2px 6px;"
        )
        hbox.addWidget(badge)

        return container

    # ═══════════════════════════════════════════════════
    # ② 知识点
    # ═══════════════════════════════════════════════════

    def _build_knowledge_points(self) -> QWidget:
        return self._build_section(
            icon=AppIcons.BOOK,
            title="知识点",
            content="慢性支气管炎的病理特征包括\n黏膜上皮损伤、杯状细胞增生、\n黏液腺肥大及管壁纤维化。",
            content_color=ThemeColors.TEXT_SECONDARY,
        )

    # ═══════════════════════════════════════════════════
    # ③ 易错率
    # ═══════════════════════════════════════════════════

    def _build_error_rate(self) -> QWidget:
        container = QWidget()
        container.setStyleSheet("background: transparent;")

        vbox = QVBoxLayout(container)
        vbox.setContentsMargins(0, 16, 0, 16)
        vbox.setSpacing(12)

        # 标题行
        title_row = QHBoxLayout()
        title_row.setSpacing(8)

        icon = QLabel(AppIcons.WARNING)
        icon.setStyleSheet("font-size: 16px; background: transparent;")
        title_row.addWidget(icon)

        title = QLabel("易错率")
        title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        title_row.addWidget(title)
        title_row.addStretch()
        vbox.addLayout(title_row)

        # 百分比数字
        self._error_rate_label = QLabel("68%")
        self._error_rate_label.setStyleSheet(
            f"color: {ThemeColors.ERROR};"
            f"font-size: {ThemeFonts.SIZE_XXL}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        vbox.addWidget(self._error_rate_label)

        # 说明文字
        hint = QLabel("这道题有 68% 的考生答错")
        hint.setStyleSheet(
            f"color: {ThemeColors.TEXT_HINT};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
        )
        vbox.addWidget(hint)

        return container

    # ═══════════════════════════════════════════════════
    # ④ AI 提示
    # ═══════════════════════════════════════════════════

    def _build_ai_tips(self) -> QWidget:
        return self._build_section(
            icon=AppIcons.BULB,
            title="AI 提示",
            content="注意区分「慢性支气管炎」与\n「慢性阻塞性肺疾病(COPD)」的\n诊断标准和病理差异。",
            content_color=ThemeColors.AI_INDIGO,
        )

    # ═══════════════════════════════════════════════════
    # ⑤ 相关章节
    # ═══════════════════════════════════════════════════

    def _build_related_chapters(self) -> QWidget:
        container = QWidget()
        container.setStyleSheet("background: transparent;")

        vbox = QVBoxLayout(container)
        vbox.setContentsMargins(0, 16, 0, 16)
        vbox.setSpacing(10)

        # 标题行
        title_row = QHBoxLayout()
        title_row.setSpacing(8)

        icon = QLabel(AppIcons.IMPORT)
        icon.setStyleSheet("font-size: 16px; background: transparent;")
        title_row.addWidget(icon)

        title = QLabel("相关章节")
        title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        title_row.addWidget(title)
        title_row.addStretch()
        vbox.addLayout(title_row)

        # 相关章节条目
        chapters = [
            (AppIcons.EXPLAIN, "慢性阻塞性肺疾病 (COPD)"),
            (AppIcons.EXPLAIN, "支气管哮喘"),
            (AppIcons.EXPLAIN, "支气管扩张症"),
        ]
        for icon_ch, name in chapters:
            item = self._build_link_item(icon_ch, name)
            vbox.addWidget(item)

        return container

    # ═══════════════════════════════════════════════════
    # ⑥ 相似题
    # ═══════════════════════════════════════════════════

    def _build_similar_questions(self) -> QWidget:
        container = QWidget()
        container.setStyleSheet("background: transparent;")

        vbox = QVBoxLayout(container)
        vbox.setContentsMargins(0, 16, 0, 16)
        vbox.setSpacing(10)

        # 标题行
        title_row = QHBoxLayout()
        title_row.setSpacing(8)

        icon = QLabel(AppIcons.LINK)
        icon.setStyleSheet("font-size: 16px; background: transparent;")
        title_row.addWidget(icon)

        title = QLabel("相似题")
        title.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        title_row.addWidget(title)
        title_row.addStretch()
        vbox.addLayout(title_row)

        # 相似题条目
        questions = [
            ("慢性支气管炎的诊断标准是？"),
            ("COPD 的肺功能检查特征？"),
            ("支气管哮喘与慢支的鉴别要点？"),
        ]
        for q_text in questions:
            item = self._build_question_item(q_text)
            vbox.addWidget(item)

        return container

    # ═══════════════════════════════════════════════════
    # 通用 Section 构建
    # ═══════════════════════════════════════════════════

    def _build_section(
        self, icon: str, title: str, content: str, content_color: str
    ) -> QWidget:
        """构建一个通用段落：图标 + 标题 + 正文"""
        container = QWidget()
        container.setStyleSheet("background: transparent;")

        vbox = QVBoxLayout(container)
        vbox.setContentsMargins(0, 16, 0, 16)
        vbox.setSpacing(10)

        # 标题行
        title_row = QHBoxLayout()
        title_row.setSpacing(8)

        icon_label = QLabel(icon)
        icon_label.setStyleSheet("font-size: 16px; background: transparent;")
        title_row.addWidget(icon_label)

        title_label = QLabel(title)
        title_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        title_row.addWidget(title_label)
        title_row.addStretch()
        vbox.addLayout(title_row)

        # 正文
        content_label = QLabel(content)
        content_label.setWordWrap(True)
        content_label.setStyleSheet(
            f"color: {content_color};"
            f"font-size: {ThemeFonts.SIZE_BODY}px;"
            f"background: transparent;"
            f"line-height: 1.6;"
        )
        vbox.addWidget(content_label)

        return container

    # ═══════════════════════════════════════════════════
    # 链接条目
    # ═══════════════════════════════════════════════════

    def _build_link_item(self, icon: str, text: str) -> QWidget:
        """构建一个可点击样式的链接条目"""
        item = QWidget()
        item.setCursor(Qt.CursorShape.PointingHandCursor)
        item.setStyleSheet(
            f"QWidget {{"
            f"  background-color: {ThemeColors.CARD_BG};"
            f"  border: 1px solid rgba(0,0,0,0.04);"
            f"  border-radius: 8px;"
            f"  padding: 0px;"
            f"}}"
            f"QWidget:hover {{"
            f"  background-color: {ThemeColors.CARD_BG_HOVER};"
            f"  border-color: {ThemeColors.PRIMARY}44;"
            f"}}"
        )

        row = QHBoxLayout(item)
        row.setContentsMargins(12, 10, 12, 10)
        row.setSpacing(8)

        icon_label = QLabel(icon)
        icon_label.setStyleSheet(
            "font-size: 14px; background: transparent; border: none;"
        )
        row.addWidget(icon_label)

        text_label = QLabel(text)
        text_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
            f"border: none;"
        )
        row.addWidget(text_label)
        row.addStretch()

        return item

    def _build_question_item(self, text: str) -> QWidget:
        """构建一个可点击样式的题目条目"""
        item = QWidget()
        item.setCursor(Qt.CursorShape.PointingHandCursor)
        item.setStyleSheet(
            f"QWidget {{"
            f"  background-color: {ThemeColors.CARD_BG};"
            f"  border: 1px solid rgba(0,0,0,0.04);"
            f"  border-radius: 8px;"
            f"  padding: 0px;"
            f"}}"
            f"QWidget:hover {{"
            f"  background-color: {ThemeColors.CARD_BG_HOVER};"
            f"  border-color: {ThemeColors.PRIMARY}44;"
            f"}}"
        )

        row = QHBoxLayout(item)
        row.setContentsMargins(12, 10, 12, 10)
        row.setSpacing(8)

        text_label = QLabel(text)
        text_label.setWordWrap(True)
        text_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"background: transparent;"
            f"border: none;"
        )
        row.addWidget(text_label)
        row.addStretch()

        return item

    # ═══════════════════════════════════════════════════
    # 分割线
    # ═══════════════════════════════════════════════════

    def _build_divider(self) -> QFrame:
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFixedHeight(1)
        line.setStyleSheet(
            f"background-color: {ThemeColors.DIVIDER};"
            f"margin: 0px;"
        )
        return line

    # ═══════════════════════════════════════════════════
    # 公开 API
    # ═══════════════════════════════════════════════════

    def setErrorRate(self, value: int):
        """设置易错率百分比，如 68"""
        self._error_rate_label.setText(f"{value}%")
