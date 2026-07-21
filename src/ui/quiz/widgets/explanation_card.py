"""
ExplanationCard — AI 解析卡片（7段式布局，为 DeepSeek 填充预留）
创建日期：2026-07-20
"""

from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QLabel, QFrame

from src.ui.widgets.glass_card import GlassCard
from src.ui.theme import ThemeColors, ThemeFonts
from src.ui.design_system import Spacing, Radius
from src.ui.icons import AppIcons


class ExplanationCard(GlassCard):
    """AI 解析 7 段卡片 — 🤖头部 / ✔为什么选X / ❌A错 / ❌C错 / 📌考点 / 🧠口诀"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet(
            "QFrame#glassCard {"
            f" background-color: rgba(255,255,255,0.55);"
            f" border-left: 3px solid {ThemeColors.AI_INDIGO};"
            f"}}"
        )
        self._build()
        self.setVisible(False)

    def _build(self):
        vbox = QVBoxLayout(self)
        vbox.setContentsMargins(24, 20, 24, 20); vbox.setSpacing(Spacing.MD)

        # -- AI header --
        hr = QHBoxLayout(); hr.setSpacing(Spacing.INLINE)
        ai_icon = QLabel(AppIcons.AI); ai_icon.setStyleSheet("font-size: 20px; background: transparent;")
        hr.addWidget(ai_icon)
        ai_title = QLabel("AI 解析"); ai_title.setStyleSheet(
            f"color: {ThemeColors.AI_INDIGO}; font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold; background: transparent;")
        hr.addWidget(ai_title); hr.addStretch()
        badge = QLabel("  AI   "); badge.setFixedHeight(22)
        badge.setStyleSheet(f"background-color: {ThemeColors.AI_INDIGO}18; color: {ThemeColors.AI_INDIGO};"
            f"font-size: {ThemeFonts.SIZE_XS}px; font-weight: bold;"
            f"border-radius: {Radius.SM}px; padding: 2px 8px;")
        hr.addWidget(badge); vbox.addLayout(hr)
        self._add_divider(vbox)

        # -- ✔ why correct --
        self._why_header, self._why_body = self._section(); vbox.addWidget(self._why_header); vbox.addWidget(self._why_body)
        self._add_divider(vbox)

        # -- ❌ why wrong A --
        self._wrong_a_h, self._wrong_a_b = self._section(); vbox.addWidget(self._wrong_a_h); vbox.addWidget(self._wrong_a_b)
        # -- ❌ why wrong C --
        self._wrong_c_h, self._wrong_c_b = self._section(); vbox.addWidget(self._wrong_c_h); vbox.addWidget(self._wrong_c_b)
        self._add_divider(vbox)

        # -- 📌 summary --
        self._sum_h, self._sum_b = self._section(); vbox.addWidget(self._sum_h); vbox.addWidget(self._sum_b)
        # -- 🧠 mnemonic --
        self._mne_h, self._mne_b = self._section(); vbox.addWidget(self._mne_h); vbox.addWidget(self._mne_b)

    def _section(self):
        h = QLabel(); h.setStyleSheet(f"color: {ThemeColors.TEXT_PRIMARY}; font-size: {ThemeFonts.SIZE_SM}px;"
            f"font-weight: bold; background: transparent;")
        b = QLabel(); b.setWordWrap(True); b.setStyleSheet(f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_BODY}px; line-height: 1.6;"
            f"background: transparent; padding: {Spacing.SM}px;"
            f"background-color: {ThemeColors.GRAY_50}; border-radius: {Radius.SM}px;")
        return h, b

    @staticmethod
    def _add_divider(layout):
        sep = QFrame(); sep.setFrameShape(QFrame.Shape.HLine)
        sep.setStyleSheet(f"color: {ThemeColors.DIVIDER}; max-height: 1px;"); layout.addWidget(sep)

    # ── Public API ─────────────────────────────────────

    def show_explanation(self, q: dict, chapter_name: str, user_answer: str):
        exp = q.get("explanation", "")
        if not exp: self.setVisible(False); return

        correct = q.get("_correct_answer", "")
        self._why_header.setText(f"✔ 为什么选 {correct}")
        self._why_body.setText(exp)

        wrong_opts = [ch for ch in ["A","B","C","D"] if ch != correct]
        for i, (hdr, body) in enumerate([(self._wrong_a_h, self._wrong_a_b), (self._wrong_c_h, self._wrong_c_b)]):
            if i < len(wrong_opts):
                wo = wrong_opts[i]; opt_text = q.get(f"option_{wo.lower()}","")[:60]
                hdr.setText(f"❌ {wo} 为什么错")
                body.setText(f"{opt_text} — 待 AI 补充分析" if opt_text else "待 AI 补充分析")
            else:
                hdr.setText("❌ 干扰项分析"); body.setText("待 AI 补充分析")

        self._sum_h.setText("📌 考点总结")
        self._sum_b.setText(f"本题考察「{chapter_name or '相关章节'}」知识点。正确答案为 {correct}。待 DeepSeek 补充详细考点分析。")
        self._mne_h.setText("🧠 记忆口诀")
        self._mne_b.setText("待 DeepSeek 生成记忆口诀…")
        self.setVisible(True)
