"""
ExamRepository — 考试数据访问
创建日期：2026-07-21
"""

import random
from src.data.repository import Repository


class ExamRepository(Repository):
    """考试数据：随机抽题、批量保存、交卷"""

    def get_random_questions(self, subject_id: int, count: int) -> list[dict]:
        """从指定科目跨章节随机抽题"""
        chapters = self._db.get_chapters_by_subject(subject_id)
        all_ids = []
        for ch in chapters:
            for q in self._db.get_questions_by_chapter(ch["id"]):
                all_ids.append(q["id"])
        if not all_ids: return []
        selected = random.sample(all_ids, min(count, len(all_ids)))
        return self._db.get_questions_by_ids(selected)

    def get_subjects_with_counts(self) -> list[dict]:
        subjects = self._db.get_subjects()
        return [s for s in subjects if s.get("question_count", 0) > 0]

    def save_exam(self, questions: list[dict], answers: dict, session_type: str = "exam"):
        """批量保存所有答题记录 + 错题写入 review_schedule"""
        for q in questions:
            qid = q["id"]
            if qid not in answers: continue
            user_ans = answers[qid]
            correct_ans = self._db.check_answer(qid)
            is_correct = (user_ans in correct_ans)
            self._db.save_answer(qid, user_ans, 1 if is_correct else 0, session_type)
            if not is_correct:
                self._db._execute(
                    "INSERT OR IGNORE INTO review_schedule "
                    "(question_id, wrong_count, next_review_date) "
                    "VALUES (?, 1, date('now', '+1 day'))", (qid,))
                self._db._execute(
                    "UPDATE review_schedule SET wrong_count = wrong_count + 1, "
                    "correct_streak = 0, next_review_date = date('now', '+1 day') "
                    "WHERE question_id = ?", (qid,))

    def submit_exam(self, questions: list[dict], answers: dict) -> dict:
        """交卷 → 保存 + 返回统计"""
        self.save_exam(questions, answers)
        total = len(questions)
        correct = 0
        for q in questions:
            qid = q["id"]
            if qid in answers and answers[qid] in self._db.check_answer(qid):
                correct += 1
        return {
            "total": total,
            "correct": correct,
            "incorrect": len(answers) - correct,
            "unanswered": total - len(answers),
            "accuracy": correct / total if total > 0 else 0.0,
        }
