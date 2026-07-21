"""
ExamService — 考试业务服务
UI → ExamService → ExamRepository → Database
"""

import time
from src.services.base_service import BaseService
from src.data.exam_repository import ExamRepository


class ExamService(BaseService):
    """考试生命周期管理"""

    def __init__(self, db=None):
        super().__init__(db)
        self._repo = ExamRepository(db) if db else None
        self._questions: list[dict] = []
        self._answers: dict = {}
        self._marked: set = set()
        self._start_ts: float = 0
        self._time_limit: int = 0
        self._subject_name: str = ""

    # ── 配置 ──────────────────────────────────────────

    def get_subjects(self) -> list[dict]:
        return self._repo.get_subjects_with_counts() if self._repo else []

    # ── start_exam ────────────────────────────────────

    def start_exam(self, subject_id: int, question_count: int,
                   time_minutes: int, subject_name: str) -> dict:
        if not self._repo: return self.fail("no db")
        questions = self._repo.get_random_questions(subject_id, question_count)
        if not questions: return self.fail("no questions")
        self._questions = questions
        self._answers.clear(); self._marked.clear()
        self._start_ts = time.time()
        self._time_limit = time_minutes * 60
        self._subject_name = subject_name
        return self.ok({
            "questions": questions,
            "question_count": len(questions),
            "time_seconds": self._time_limit,
        })

    # ── 答题 ─────────────────────────────────────────

    def record_answer(self, question_id: int, answer: str):
        self._answers[question_id] = answer

    def get_answer(self, qid: int) -> str:
        return self._answers.get(qid, "")

    # ── 标记 ─────────────────────────────────────────

    def toggle_mark(self, qid: int) -> bool:
        if qid in self._marked: self._marked.discard(qid); return False
        self._marked.add(qid); return True

    def is_marked(self, qid: int) -> bool: return qid in self._marked

    # ── 计时 ─────────────────────────────────────────

    def get_remaining_seconds(self) -> int:
        return max(0, self._time_limit - int(time.time() - self._start_ts))

    def get_elapsed_seconds(self) -> int:
        return int(time.time() - self._start_ts)

    # ── submit_exam ──────────────────────────────────

    def submit_exam(self) -> dict:
        """交卷 → 保存 + 返回成绩"""
        if not self._repo: return self.fail("no db")
        stats = self._repo.submit_exam(self._questions, self._answers)
        elapsed = self.get_elapsed_seconds()
        return self.ok({**stats, **self._time_result(elapsed)})

    # ── calculate_score ──────────────────────────────

    def calculate_score(self) -> dict:
        total = len(self._questions)
        correct = 0
        for q in self._questions:
            qid = q["id"]
            if qid in self._answers:
                if self._answers[qid] in self._db.check_answer(qid):
                    correct += 1
        return {"total": total, "correct": correct, "accuracy": correct / total if total else 0}

    # ── generate_result ──────────────────────────────

    def generate_result(self, stats: dict) -> dict:
        total = stats["total"]; correct = stats["correct"]; rate = stats["accuracy"]
        if rate >= 0.9:    grade, hint = "A", "优秀！掌握非常扎实"
        elif rate >= 0.7:  grade, hint = "B", "不错，还有提升空间"
        elif rate >= 0.6:  grade, hint = "C", "通过，建议复习错题"
        else:              grade, hint = "D", "加油，系统复习后再来"
        return {
            **stats,
            "grade": grade, "hint": hint,
            "subject": self._subject_name,
            "elapsed_seconds": self.get_elapsed_seconds(),
        }

    # ── 查询 ─────────────────────────────────────────

    def get_question(self, idx: int) -> dict | None:
        if 0 <= idx < len(self._questions): return self._questions[idx]
        return None

    def question_count(self) -> int: return len(self._questions)
    def answered_count(self) -> int: return len(self._answers)
    def marked_count(self) -> int: return len(self._marked)

    # ── 内部 ─────────────────────────────────────────

    def _time_result(self, elapsed: int) -> dict:
        m, s = divmod(elapsed, 60)
        return {"time_taken": f"{m}分{s}秒", "time_seconds": elapsed}
