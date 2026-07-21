"""
HomeService — 首页 + 章节服务
创建日期：2026-07-21
"""

from src.services.base_service import BaseService
from src.data.home_repository import HomeRepository
from src.services.ai_service import AIService


class HomeService(BaseService):
    """首页 Dashboard + 章节列表"""

    def __init__(self, db=None):
        super().__init__(db)
        self._repo = HomeRepository(db) if db else None
        self._ai = AIService(db)

    # ── 首页 ──────────────────────────────────────────

    def get_dashboard(self) -> dict:
        return self._repo.get_dashboard() if self._repo else {}

    def get_recent(self, limit: int = 3) -> list[dict]:
        return self._repo.list_recent_records(limit) if self._repo else []

    def get_ai_advice(self, stats: dict) -> str:
        return self._ai.get_study_advice(stats)

    def get_ai_subject(self, stats: dict) -> str:
        return self._ai.recommend_subject(stats)

    # ── 章节推荐 ──────────────────────────────────────

    @staticmethod
    def recommend_chapter(chapters: list[dict]) -> dict | None:
        if not chapters: return None
        in_progress = [c for c in chapters if 0 < c.get("correct_rate", 0) < 0.6]
        if in_progress: return min(in_progress, key=lambda c: c["correct_rate"])
        fresh = [c for c in chapters if c.get("correct_rate", 0) == 0]
        if fresh: return fresh[0]
        return min(chapters, key=lambda c: c["correct_rate"])

    # ── 章节 ──────────────────────────────────────────

    def get_subjects(self) -> list[dict]:
        return self._repo.list_subjects() if self._repo else []

    def get_chapters(self, subject_id: int) -> list[dict]:
        return self._repo.list_chapters(subject_id) if self._repo else []
