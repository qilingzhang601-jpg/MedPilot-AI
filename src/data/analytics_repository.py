"""
AnalyticsRepository — 学习数据中心（verb_noun 统一命名）
创建日期：2026-07-21
"""

import datetime, random

from src.data.repository import Repository


class AnalyticsRepository(Repository):
    """学习数据中心数据（部分 Mock → 后续全部真实查询）"""

    def get_dashboard(self) -> dict:
        """学习概览统计"""
        home = self._db.get_home_stats()
        return {
            "today_minutes": 48,
            "streak_days": home["streak_days"],
            "total_minutes": 1240,
            "correct_rate": home["correct_rate"],
        }

    def get_trend(self, days: int = 7) -> list[dict]:
        """最近 N 天学习趋势（Mock → 后续从 answer_records 聚合）"""
        today = datetime.date.today()
        random.seed(today.toordinal())
        return [
            {"label": (today - datetime.timedelta(days=days-1-i)).strftime("%m/%d"),
             "value": random.randint(15, 90)}
            for i in range(days)
        ]

    def list_subjects(self) -> list[dict]:
        """各科学习进度"""
        return self._db.get_subjects()
