"""
AIRepository — AI 功能接口（verb_noun 统一命名，占位 → DeepSeek）
创建日期：2026-07-21
"""

from src.data.repository import Repository


class AIRepository(Repository):
    """AI 功能接口 — 当前占位，后续接入 DeepSeek API"""

    def explain_question(self, question: dict) -> dict:
        """AI 解析题目 → {why_correct, wrong_analysis, summary, mnemonic}"""
        return {
            "why_correct": "待 DeepSeek 生成解析",
            "wrong_analysis": {},
            "summary": "待 DeepSeek 生成考点总结",
            "mnemonic": "待 DeepSeek 生成记忆口诀",
        }

    def generate_mnemonic(self, keyword: str) -> str:
        """生成记忆口诀"""
        return f"待 DeepSeek 为「{keyword}」生成口诀"

    def analyze_weakness(self, stats: dict) -> list[dict]:
        """弱项分析 → [{"subject": str, "suggestion": str}, ...]"""
        return [{"subject": "待分析", "suggestion": "待 DeepSeek 生成建议"}]

    def get_advice(self, home_stats: dict) -> str:
        """基于统计数据生成学习建议"""
        rate = home_stats.get("correct_rate", 0)
        total = home_stats.get("total_answers", 0)
        if total == 0:
            return "欢迎使用 MedPilot AI！建议从导入题库开始。"
        if rate < 0.6:
            return "正确率还有提升空间，建议从基础章节开始系统复习。"
        if rate < 0.8:
            return "保持当前节奏，重点突破薄弱章节。"
        return "掌握得很好！尝试挑战更高难度的题目。"
