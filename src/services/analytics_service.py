"""
AnalyticsService — 学习统计服务
创建日期：2026-07-21
"""

from src.services.base_service import BaseService
from src.data.analytics_repository import AnalyticsRepository


class AnalyticsService(BaseService):
    """学习数据中心服务"""

    def __init__(self, db=None):
        super().__init__(db)
        self._repo = AnalyticsRepository(db) if db else None

    def get_dashboard(self) -> dict:
        """学习概览"""
        return self._repo.get_dashboard() if self._repo else {}

    def get_trend(self, days: int = 7) -> list[dict]:
        """学习趋势"""
        return self._repo.get_trend(days) if self._repo else []

    def get_subjects(self) -> list[dict]:
        """各科进度"""
        return self._repo.list_subjects() if self._repo else []
