"""
HomeRepository — 首页 / 章节列表数据（verb_noun 统一命名）
创建日期：2026-07-21
"""

from src.data.repository import Repository


class HomeRepository(Repository):
    """首页 Dashboard + 章节列表 + 导入"""

    # ── 科目 ──────────────────────────────────────────

    def list_subjects(self) -> list[dict]:
        """所有科目（含题目数）"""
        return self._db.get_subjects()

    # ── 章节 ──────────────────────────────────────────

    def list_chapters(self, subject_id: int) -> list[dict]:
        """某科目的章节列表（含正确率）"""
        return self._db.get_chapters_by_subject(subject_id)

    # ── 首页统计 ──────────────────────────────────────

    def get_dashboard(self) -> dict:
        """首页统计：累计/今日答题数、正确率、连续天数、待复习"""
        return self._db.get_home_stats()

    # ── 最近记录 ──────────────────────────────────────

    def list_recent_records(self, limit: int = 3) -> list[dict]:
        """最近答题记录"""
        return self._db.get_recent_records(limit=limit)

    # ── 导入 ──────────────────────────────────────────

    def import_questions(self, questions: list[dict]) -> int:
        """批量导入题目"""
        return self._db.insert_questions(questions)
