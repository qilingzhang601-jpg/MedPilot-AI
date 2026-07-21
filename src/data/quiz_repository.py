"""
QuizRepository — 答题数据访问（verb_noun 统一命名）
创建日期：2026-07-21
"""

from src.data.repository import Repository


class QuizRepository(Repository):
    """答题数据：题目加载 / 答案校验 / 答题记录 / 复习计划"""

    # ── 题目查询 ──────────────────────────────────────

    def list_questions(self, chapter_id: int) -> list[dict]:
        """章节题目列表"""
        return self._db.get_questions_by_chapter(chapter_id)

    def list_questions_by_ids(self, question_ids: list[int]) -> list[dict]:
        """按 ID 列表获取题目"""
        return self._db.get_questions_by_ids(question_ids)

    def get_answer(self, question_id: int) -> str:
        """查正确答案（A/B/C/D）"""
        return self._db.check_answer(question_id)

    # ── 答题记录 ──────────────────────────────────────

    def save_answer(self, question_id: int, user_answer: str,
                    is_correct: bool, session_type: str = "chapter"):
        """保存一条答题记录"""
        self._db.save_answer(question_id, user_answer,
                             1 if is_correct else 0, session_type)

    # ── 复习计划 ──────────────────────────────────────

    def track_wrong_answer(self, question_id: int):
        """答错 → 写入 review_schedule"""
        self._db._execute(
            "INSERT OR IGNORE INTO review_schedule "
            "(question_id, wrong_count, next_review_date) "
            "VALUES (?, 1, date('now', '+1 day'))",
            (question_id,))
        self._db._execute(
            "UPDATE review_schedule SET wrong_count = wrong_count + 1, "
            "correct_streak = 0, next_review_date = date('now', '+1 day') "
            "WHERE question_id = ?",
            (question_id,))

    def submit_review(self, question_id: int, is_correct: bool):
        """复习结果 → 更新间隔"""
        from src.core.review_engine import ReviewEngine
        ReviewEngine(self._db).record_review(question_id, is_correct)

    # ── 复习查询 ──────────────────────────────────────

    def list_pending_reviews(self) -> list[dict]:
        return self._db.get_pending_reviews()

    def list_mastered_reviews(self) -> list[dict]:
        return self._db.get_mastered_reviews()
