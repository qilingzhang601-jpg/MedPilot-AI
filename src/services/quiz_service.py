"""
QuizService — 答题业务服务
创建日期：2026-07-21

页面 → QuizService → QuizRepository → Database
"""

from src.services.base_service import BaseService
from src.data.quiz_repository import QuizRepository


class QuizService(BaseService):
    """答题服务 — 封装完整的答题生命周期"""

    def __init__(self, db=None):
        super().__init__(db)
        self._repo = QuizRepository(db) if db else None
        self._session_answers: dict = {}
        self._session_results: dict = {}
        self._bookmarked: set = set()

    # ── 会话 ──────────────────────────────────────────

    def start_session(self, chapter_id: int) -> list[dict]:
        """开始答题 → 返回题目列表"""
        if not self._repo: return []
        self._session_answers.clear()
        self._session_results.clear()
        return self._repo.list_questions(chapter_id)

    def load_questions_by_ids(self, question_ids: list[int]) -> list[dict]:
        if not self._repo: return []
        return self._repo.list_questions_by_ids(question_ids)

    # ── 提交答案 ─────────────────────────────────────

    def submit_answer(self, question_id: int, user_answer: str,
                      session_type: str = "chapter") -> dict:
        """
        提交答案 → 返回 {correct_answer, is_correct, ...}
        """
        if not self._repo: return self.fail("no db")
        correct = self._repo.get_answer(question_id)
        is_correct = (user_answer in correct)
        self._repo.save_answer(question_id, user_answer, is_correct, session_type)

        if session_type == "review":
            self._repo.submit_review(question_id, is_correct)
        elif not is_correct:
            self._repo.track_wrong_answer(question_id)

        self._session_answers[question_id] = user_answer
        self._session_results[question_id] = is_correct
        return self.ok({"correct_answer": correct, "is_correct": is_correct})

    # ── 正确率 ──────────────────────────────────────

    def get_accuracy(self) -> float:
        if not self._session_results: return 0.0
        return sum(1 for v in self._session_results.values() if v) / len(self._session_results)

    def get_score(self) -> tuple[int, int]:
        """返回 (correct, total)"""
        total = len(self._session_results)
        correct = sum(1 for v in self._session_results.values() if v)
        return correct, total

    # ── 收藏 ────────────────────────────────────────

    def toggle_bookmark(self, question_id: int) -> bool:
        if question_id in self._bookmarked:
            self._bookmarked.discard(question_id); return False
        else:
            self._bookmarked.add(question_id); return True

    def is_bookmarked(self, question_id: int) -> bool:
        return question_id in self._bookmarked

    # ── 复习 ────────────────────────────────────────

    def get_pending_reviews(self) -> list[dict]:
        return self._repo.list_pending_reviews() if self._repo else []

    def get_mastered_reviews(self) -> list[dict]:
        return self._repo.list_mastered_reviews() if self._repo else []
