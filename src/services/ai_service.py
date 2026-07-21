"""
AIService — AI 功能接口（占位 → DeepSeek）
创建日期：2026-07-21
"""

from src.services.base_service import BaseService


class AIService(BaseService):
    """
    AI 服务接口。

    当前全部基于规则引擎。
    后续接入 DeepSeek API：在此层构建 prompt + 解析响应 + 缓存。
    """

    # ── 学习建议 ──────────────────────────────────────

    def get_study_advice(self, stats: dict) -> str:
        rate = stats.get("correct_rate", 0)
        total = stats.get("total_answers", 0)
        if total == 0: return "欢迎使用 MedPilot AI！建议从导入题库开始。"
        if rate < 0.6: return "正确率还有提升空间，建议从基础章节开始系统复习。"
        if rate < 0.8: return "保持当前节奏，重点突破薄弱章节。"
        return "掌握得很好！尝试挑战更高难度的题目。"

    def recommend_subject(self, stats: dict) -> str:
        rate = stats.get("correct_rate", 0)
        if rate < 0.6: return "病理学"
        if rate < 0.8: return "生理学"
        return "药理学"

    # ── AI 接口（占位）────────────────────────────────

    def generate_plan(self, stats: dict) -> dict:
        """生成学习计划 → DeepSeek"""
        return self.ok({"tasks": [], "tip": "待 DeepSeek 接入"})

    def daily_advice(self) -> str:
        """每日建议 → DeepSeek"""
        return "待 DeepSeek 生成每日建议"

    def explain_question(self, question: dict) -> dict:
        """AI 解析题目 → DeepSeek"""
        return {
            "why_correct": "待 DeepSeek 生成解析",
            "wrong_analysis": {},
            "summary": "待 DeepSeek 生成考点总结",
            "mnemonic": "待 DeepSeek 生成记忆口诀",
        }

    def summarize_wrongbook(self, wrong_questions: list[dict]) -> str:
        """错题总结 → DeepSeek"""
        return "待 DeepSeek 分析错题"

    def ask(self, question: str, context: dict = None) -> str:
        """自由问答 → DeepSeek"""
        return f"AI 助手：收到你的问题「{question[:30]}...」，待 DeepSeek 接入。"
