"""
文件名：review_engine.py
功能说明：遗忘曲线复习引擎 — 间隔重复算法 + 复习计划管理
创建日期：2026-07-18
"""

import datetime
from typing import Optional


# ── 复习间隔常量 ──────────────────────────────────

# 复习间隔（天）：根据 correct_streak 确定下一轮复习时间
# 索引即 correct_streak 值
INTERVALS = [1, 3, 7, 14]

# 连续答对此次数后标记为"已掌握"
MASTERY_STREAK = 3


class ReviewEngine:
    """
    复习引擎 — 管理间隔重复逻辑。

    算法：
        - 首次答错 → next_review = 1 天后
        - 复习答对 → correct_streak+1，间隔按 [1, 3, 7, 14] 递增
        - 连续答对 3 次 → is_mastered = 1，不再推送
        - 复习答错 → correct_streak 重置为 0，wrong_count+1，间隔回到 1 天

    用法：
        engine = ReviewEngine(db)
        engine.record_review(question_id, is_correct=True)
        pending = engine.get_pending_reviews()
    """

    def __init__(self, db):
        """
        参数：
            db: Database 实例
        """
        self._db = db

    # ── 查询 ─────────────────────────────────────

    def get_pending_reviews(self, limit: int = None) -> list[dict]:
        """获取今日待复习题目"""
        return self._db.get_pending_reviews(limit=limit)

    def get_mastered_reviews(self, limit: int = None) -> list[dict]:
        """获取已掌握题目"""
        return self._db.get_mastered_reviews(limit=limit)

    def get_pending_count(self) -> int:
        """获取今日待复习数量"""
        return self._db.get_pending_review_count()

    def get_mastered_count(self) -> int:
        """获取已掌握数量"""
        return self._db.get_mastered_review_count()

    # ── 核心算法 ─────────────────────────────────

    def record_review(self, question_id: int, is_correct: bool):
        """
        记录一次复习结果并更新间隔。

        参数：
            question_id: 题目 ID
            is_correct: 是否答对
        """
        # 获取当前复习状态
        current = self._db._fetchone(
            "SELECT * FROM review_schedule WHERE question_id = ?",
            (question_id,)
        )

        if current is None:
            # 题目尚未在复习计划中（不应该发生，但做防御）
            if not is_correct:
                self._add_to_schedule(question_id)
            return

        today = datetime.date.today().isoformat()

        if is_correct:
            new_streak = current["correct_streak"] + 1
            new_wrong = current["wrong_count"]

            if new_streak >= MASTERY_STREAK:
                # 已掌握！
                self._db._execute("""
                    UPDATE review_schedule
                    SET correct_streak = ?,
                        is_mastered = 1,
                        next_review_date = ?
                    WHERE question_id = ?
                """, (new_streak, today, question_id))
            else:
                # 延长间隔
                interval = INTERVALS[min(new_streak, len(INTERVALS) - 1)]
                next_date = (
                    datetime.date.today() + datetime.timedelta(days=interval)
                ).isoformat()
                self._db._execute("""
                    UPDATE review_schedule
                    SET correct_streak = ?,
                        next_review_date = ?
                    WHERE question_id = ?
                """, (new_streak, next_date, question_id))
        else:
            # 答错 → 重置
            new_wrong = current["wrong_count"] + 1
            next_date = (
                datetime.date.today() + datetime.timedelta(days=1)
            ).isoformat()
            self._db._execute("""
                UPDATE review_schedule
                SET wrong_count = ?,
                    correct_streak = 0,
                    next_review_date = ?
                WHERE question_id = ?
            """, (new_wrong, next_date, question_id))

    def _add_to_schedule(self, question_id: int):
        """将题目加入复习计划（首次答错时调用）"""
        today = datetime.date.today().isoformat()
        self._db._execute("""
            INSERT OR REPLACE INTO review_schedule
                (question_id, wrong_count, correct_streak, next_review_date, is_mastered)
            VALUES (?, 1, 0, date(?, '+1 day'), 0)
        """, (question_id, today))

    # ── 统计 ─────────────────────────────────────

    def get_stats(self) -> dict:
        """
        获取复习统计数据。

        返回：
            dict: {
                pending_count: 今日待复习数,
                mastered_count: 已掌握数,
                total_wrong: 累计收录错题总数,
                mastery_rate: 掌握率 (0.0~1.0)
            }
        """
        pending = self.get_pending_count()
        mastered = self.get_mastered_count()
        total = pending + mastered
        rate = mastered / total if total > 0 else 0.0
        return {
            "pending_count": pending,
            "mastered_count": mastered,
            "total_wrong": total,
            "mastery_rate": rate,
        }

    def get_next_review_date(self, question_id: int) -> Optional[str]:
        """获取某题的下一复习日期"""
        row = self._db._fetchone(
            "SELECT next_review_date FROM review_schedule WHERE question_id = ?",
            (question_id,)
        )
        return row["next_review_date"] if row else None

    # ── 每日维护 ─────────────────────────────────

    def daily_check(self) -> dict:
        """
        每日启动时调用，返回今日复习概况。

        返回：
            dict: {pending_count, mastered_count, overdue_count}
        """
        today = datetime.date.today().isoformat()
        # 逾期未复习的题目（next_review_date < today）
        overdue = self._db._fetchone("""
            SELECT COUNT(*) AS cnt
            FROM review_schedule
            WHERE is_mastered = 0 AND next_review_date < ?
        """, (today,))
        overdue_count = overdue["cnt"] if overdue else 0

        return {
            "pending_count": self.get_pending_count(),
            "mastered_count": self.get_mastered_count(),
            "overdue_count": overdue_count,
        }
