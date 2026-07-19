"""
文件名：database.py
功能说明：数据库操作核心模块 — 建表、CRUD、统计数据
创建日期：2026-07-15
"""

import os
import sqlite3
import datetime
from contextlib import contextmanager

# ── 常量 ──────────────────────────────────────────

# 数据库文件放在项目根目录（与 main.py 同级）
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)
))), "medexam.db")

# ── 数据库管理类 ──────────────────────────────────


class Database:
    """
    数据库管理类。

    用法：
        db = Database()
        db.init_db()       # 首次运行时创建表并预填数据
        stats = db.get_home_stats()  # 读取首页统计数据
    """

    def __init__(self, db_path: str = DB_PATH):
        self._db_path = db_path

    # ── 连接管理 ───────────────────────────────────

    @contextmanager
    def _connect(self):
        """获取数据库连接（上下文管理器，自动提交/关闭）"""
        conn = sqlite3.connect(self._db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _execute(self, sql: str, params=()):
        """执行单条 SQL（INSERT/UPDATE/DELETE），返回 lastrowid"""
        with self._connect() as conn:
            cur = conn.execute(sql, params)
            return cur.lastrowid

    def _fetchone(self, sql: str, params=()):
        """执行查询，返回单行 dict"""
        with self._connect() as conn:
            cur = conn.execute(sql, params)
            row = cur.fetchone()
            return dict(row) if row else None

    def _fetchall(self, sql: str, params=()):
        """执行查询，返回多行 dict 列表"""
        with self._connect() as conn:
            cur = conn.execute(sql, params)
            return [dict(row) for row in cur.fetchall()]

    # ── 建表 ──────────────────────────────────────

    def init_db(self):
        """初始化数据库：建表 + 预填数据（幂等，可重复调用）"""
        self._create_tables()
        self._seed_data()

    def _create_tables(self):
        """创建所有表（IF NOT EXISTS）"""
        with self._connect() as conn:
            conn.executescript("""
                -- 科目表
                CREATE TABLE IF NOT EXISTS subjects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    icon TEXT,
                    color TEXT
                );

                -- 章节表
                CREATE TABLE IF NOT EXISTS chapters (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    subject_id INTEGER NOT NULL,
                    name TEXT NOT NULL,
                    order_num INTEGER DEFAULT 0,
                    unlock_threshold REAL DEFAULT 0.6,
                    FOREIGN KEY (subject_id) REFERENCES subjects(id)
                );

                -- 题目表
                CREATE TABLE IF NOT EXISTS questions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    chapter_id INTEGER NOT NULL,
                    question_text TEXT NOT NULL,
                    option_a TEXT,
                    option_b TEXT,
                    option_c TEXT,
                    option_d TEXT,
                    correct_answer TEXT NOT NULL,
                    explanation TEXT,
                    source TEXT,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (chapter_id) REFERENCES chapters(id)
                );

                -- 答题记录表
                CREATE TABLE IF NOT EXISTS answer_records (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    question_id INTEGER NOT NULL,
                    user_answer TEXT,
                    is_correct INTEGER DEFAULT 0,
                    answered_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    session_type TEXT DEFAULT 'chapter',
                    FOREIGN KEY (question_id) REFERENCES questions(id)
                );

                -- 复习计划表
                CREATE TABLE IF NOT EXISTS review_schedule (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    question_id INTEGER NOT NULL UNIQUE,
                    wrong_count INTEGER DEFAULT 0,
                    correct_streak INTEGER DEFAULT 0,
                    next_review_date DATE,
                    is_mastered INTEGER DEFAULT 0,
                    FOREIGN KEY (question_id) REFERENCES questions(id)
                );
            """)

    def _seed_data(self):
        """预填科目和示例章节数据（仅当表为空时）"""
        with self._connect() as conn:
            existing = conn.execute(
                "SELECT COUNT(*) as cnt FROM subjects"
            ).fetchone()
            if existing["cnt"] > 0:
                return  # 已有数据，不重复插入

            # 插入 3 个科目
            conn.execute(
                "INSERT INTO subjects (id, name, icon, color) VALUES (1, ?, ?, ?)",
                ("西医综合", "🩺", "#1565C0")
            )
            conn.execute(
                "INSERT INTO subjects (id, name, icon, color) VALUES (2, ?, ?, ?)",
                ("考研英语", "📖", "#2E7D32")
            )
            conn.execute(
                "INSERT INTO subjects (id, name, icon, color) VALUES (3, ?, ?, ?)",
                ("考研政治", "📜", "#F57F17")
            )

            # 插入西医综合的 5 个示例章节
            xi_chapters = [
                (1, "呼吸系统疾病", 1),
                (1, "循环系统疾病", 2),
                (1, "消化系统疾病", 3),
                (1, "泌尿系统疾病", 4),
                (1, "血液系统疾病", 5),
            ]
            conn.executemany(
                "INSERT INTO chapters (subject_id, name, order_num) VALUES (?, ?, ?)",
                xi_chapters
            )

    # ── 科目相关 ──────────────────────────────────

    def get_subjects(self) -> list[dict]:
        """获取所有科目，含题目总数"""
        return self._fetchall("""
            SELECT
                s.id, s.name, s.icon, s.color,
                COUNT(q.id) AS question_count
            FROM subjects s
            LEFT JOIN chapters c ON c.subject_id = s.id
            LEFT JOIN questions q ON q.chapter_id = c.id
            GROUP BY s.id
            ORDER BY s.id
        """)

    # ── 章节相关 ──────────────────────────────────

    def get_chapters_by_subject(self, subject_id: int) -> list[dict]:
        """
        获取指定科目的所有章节。

        参数：
            subject_id: 科目 ID
        返回：
            list[dict]: 章节列表，含题目数、正确率等
        """
        return self._fetchall("""
            SELECT
                c.id, c.name, c.order_num, c.unlock_threshold,
                COUNT(q.id) AS question_count,
                COALESCE(
                    ROUND(
                        CAST(SUM(CASE WHEN ar.is_correct = 1 THEN 1 ELSE 0 END) AS REAL)
                        / NULLIF(COUNT(ar.id), 0),
                        2
                    ), 0
                ) AS correct_rate
            FROM chapters c
            LEFT JOIN questions q ON q.chapter_id = c.id
            LEFT JOIN answer_records ar ON ar.question_id = q.id
            WHERE c.subject_id = ?
            GROUP BY c.id
            ORDER BY c.order_num
        """, (subject_id,))

    # ── 题目相关 ──────────────────────────────────

    def get_questions_by_chapter(self, chapter_id: int) -> list[dict]:
        """
        获取指定章节的所有题目（不包含答案，用于答题）。

        参数：
            chapter_id: 章节 ID
        返回：
            list[dict]: 题目列表
        """
        return self._fetchall("""
            SELECT id, question_text,
                   option_a, option_b, option_c, option_d,
                   explanation
            FROM questions
            WHERE chapter_id = ?
            ORDER BY id
        """, (chapter_id,))

    def get_question_count_for_chapter(self, chapter_id: int) -> int:
        """获取指定章节的题目总数"""
        row = self._fetchone(
            "SELECT COUNT(*) AS cnt FROM questions WHERE chapter_id = ?",
            (chapter_id,)
        )
        return row["cnt"] if row else 0

    def check_answer(self, question_id: int) -> str:
        """
        查询正确答案。

        参数：
            question_id: 题目 ID
        返回：
            str: 正确选项（A/B/C/D）
        """
        row = self._fetchone(
            "SELECT correct_answer FROM questions WHERE id = ?",
            (question_id,)
        )
        return row["correct_answer"] if row else ""

    def insert_questions(self, questions: list[dict]) -> int:
        """
        批量插入题目。

        参数：
            questions: [{
                chapter_id, question_text,
                option_a, option_b, option_c, option_d,
                correct_answer, explanation, source
            }, ...]
        返回：
            int: 插入的题目数量
        """
        count = 0
        with self._connect() as conn:
            for q in questions:
                conn.execute("""
                    INSERT INTO questions
                        (chapter_id, question_text,
                         option_a, option_b, option_c, option_d,
                         correct_answer, explanation, source)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    q["chapter_id"], q["question_text"],
                    q.get("option_a", ""), q.get("option_b", ""),
                    q.get("option_c", ""), q.get("option_d", ""),
                    q["correct_answer"], q.get("explanation", ""),
                    q.get("source", "")
                ))
                count += 1
        return count

    # ── 答题记录 ──────────────────────────────────

    def save_answer(self, question_id: int, user_answer: str,
                    is_correct: int, session_type: str = "chapter"):
        """
        保存一条答题记录。

        参数：
            question_id: 题目 ID
            user_answer: 用户选择的选项
            is_correct: 0 或 1
            session_type: 'chapter' / 'exam' / 'review'
        """
        self._execute("""
            INSERT INTO answer_records (question_id, user_answer, is_correct, session_type)
            VALUES (?, ?, ?, ?)
        """, (question_id, user_answer, is_correct, session_type))

    # ── 首页统计数据 ──────────────────────────────

    def get_home_stats(self) -> dict:
        """
        获取首页统计数据。

        返回：
            dict: {
                total_answers: 累计答题数,
                today_answers: 今日答题数,
                correct_rate: 总体正确率 (0.0~1.0),
                streak_days: 连续学习天数,
                pending_review: 今日待复习数
            }
        """
        today = datetime.date.today().isoformat()

        # 累计答题
        total = self._fetchone(
            "SELECT COUNT(*) AS cnt FROM answer_records"
        )
        total_answers = total["cnt"] if total else 0

        # 今日答题
        today_row = self._fetchone(
            "SELECT COUNT(*) AS cnt FROM answer_records WHERE date(answered_at) = ?",
            (today,)
        )
        today_answers = today_row["cnt"] if today_row else 0

        # 总体正确率
        rate_row = self._fetchone("""
            SELECT
                COALESCE(
                    ROUND(
                        CAST(SUM(is_correct) AS REAL) / NULLIF(COUNT(*), 0), 2
                    ), 0
                ) AS rate
            FROM answer_records
        """)
        correct_rate = rate_row["rate"] if rate_row else 0.0

        # 连续学习天数（从今天往回数）
        streak_days = 0
        with self._connect() as conn:
            rows = conn.execute("""
                SELECT DISTINCT date(answered_at) as d
                FROM answer_records
                ORDER BY d DESC
            """).fetchall()
            dates = [row["d"] for row in rows]
            if dates:
                check = datetime.date.today()
                for d in dates:
                    expected = check.isoformat()
                    if d == expected:
                        streak_days += 1
                        check = check - datetime.timedelta(days=1)
                    else:
                        break

        # 今日待复习
        review_row = self._fetchone("""
            SELECT COUNT(*) AS cnt
            FROM review_schedule
            WHERE is_mastered = 0 AND next_review_date <= ?
        """, (today,))
        pending_review = review_row["cnt"] if review_row else 0

        return {
            "total_answers": total_answers,
            "today_answers": today_answers,
            "correct_rate": correct_rate,
            "streak_days": streak_days,
            "pending_review": pending_review,
        }

    # ── 复习计划相关 ──────────────────────────────

    def get_pending_reviews(self, limit: int = None) -> list[dict]:
        """
        获取今日待复习的题目列表。

        参数：
            limit: 返回条数限制，None 表示全部
        返回：
            list[dict]: 题目信息 + 复习计划字段
        """
        today = datetime.date.today().isoformat()
        sql = """
            SELECT
                rs.id AS schedule_id,
                rs.question_id,
                rs.wrong_count,
                rs.correct_streak,
                rs.next_review_date,
                rs.is_mastered,
                q.question_text,
                q.correct_answer,
                q.explanation,
                q.option_a, q.option_b, q.option_c, q.option_d,
                c.name AS chapter_name,
                s.name AS subject_name
            FROM review_schedule rs
            JOIN questions q ON q.id = rs.question_id
            JOIN chapters c ON c.id = q.chapter_id
            JOIN subjects s ON s.id = c.subject_id
            WHERE rs.is_mastered = 0 AND rs.next_review_date <= ?
            ORDER BY rs.next_review_date ASC, rs.wrong_count DESC
        """
        if limit is not None:
            sql += f" LIMIT {int(limit)}"
        return self._fetchall(sql, (today,))

    def get_mastered_reviews(self, limit: int = None) -> list[dict]:
        """
        获取已掌握的错题列表。

        参数：
            limit: 返回条数限制，None 表示全部
        返回：
            list[dict]: 已掌握的题目信息
        """
        sql = """
            SELECT
                rs.id AS schedule_id,
                rs.question_id,
                rs.wrong_count,
                rs.correct_streak,
                rs.next_review_date,
                rs.is_mastered,
                q.question_text,
                q.explanation,
                q.option_a, q.option_b, q.option_c, q.option_d,
                c.name AS chapter_name,
                s.name AS subject_name
            FROM review_schedule rs
            JOIN questions q ON q.id = rs.question_id
            JOIN chapters c ON c.id = q.chapter_id
            JOIN subjects s ON s.id = c.subject_id
            WHERE rs.is_mastered = 1
            ORDER BY rs.next_review_date DESC
        """
        if limit is not None:
            sql += f" LIMIT {int(limit)}"
        return self._fetchall(sql)

    def get_review_count_by_date(self) -> list[dict]:
        """
        获取每日待复习数量统计（用于趋势图）。

        返回：
            list[dict]: [{"date": "2026-07-18", "count": 5}, ...]
        """
        return self._fetchall("""
            SELECT
                next_review_date AS date,
                COUNT(*) AS count
            FROM review_schedule
            WHERE is_mastered = 0
            GROUP BY next_review_date
            ORDER BY next_review_date
        """)

    def get_pending_review_count(self) -> int:
        """获取今日待复习题目数量"""
        today = datetime.date.today().isoformat()
        row = self._fetchone("""
            SELECT COUNT(*) AS cnt
            FROM review_schedule
            WHERE is_mastered = 0 AND next_review_date <= ?
        """, (today,))
        return row["cnt"] if row else 0

    def get_mastered_review_count(self) -> int:
        """获取已掌握错题数量"""
        row = self._fetchone("""
            SELECT COUNT(*) AS cnt
            FROM review_schedule
            WHERE is_mastered = 1
        """)
        return row["cnt"] if row else 0

    def get_review_question_ids(self) -> list[int]:
        """
        获取今日待复习的题目 ID 列表（供 QuizPage 加载用）。

        返回：
            list[int]: 题目 ID 列表
        """
        today = datetime.date.today().isoformat()
        rows = self._fetchall("""
            SELECT rs.question_id
            FROM review_schedule rs
            WHERE rs.is_mastered = 0 AND rs.next_review_date <= ?
            ORDER BY rs.next_review_date ASC, rs.wrong_count DESC
        """, (today,))
        return [r["question_id"] for r in rows]

    def get_questions_by_ids(self, question_ids: list[int]) -> list[dict]:
        """
        根据题目 ID 列表获取题目详情。

        参数：
            question_ids: 题目 ID 列表
        返回：
            list[dict]: 题目列表（保持传入顺序）
        """
        if not question_ids:
            return []
        placeholders = ",".join(["?" for _ in question_ids])
        rows = self._fetchall(
            f"""SELECT id, question_text,
                       option_a, option_b, option_c, option_d,
                       correct_answer, explanation,
                       chapter_id
                FROM questions
                WHERE id IN ({placeholders})""",
            tuple(question_ids)
        )
        # 按传入顺序排列
        row_map = {r["id"]: r for r in rows}
        return [row_map[qid] for qid in question_ids if qid in row_map]

    # ── 最近记录 ──────────────────────────────────

    def get_recent_records(self, limit: int = 3) -> list[dict]:
        """
        获取最近的答题记录。

        参数：
            limit: 返回记录条数
        返回：
            list[dict]: 最近答题记录，含科目、章节、题目信息
        """
        return self._fetchall("""
            SELECT
                ar.id, ar.is_correct, ar.answered_at,
                q.question_text,
                c.name AS chapter_name,
                s.name AS subject_name
            FROM answer_records ar
            JOIN questions q ON q.id = ar.question_id
            JOIN chapters c ON c.id = q.chapter_id
            JOIN subjects s ON s.id = c.subject_id
            ORDER BY ar.answered_at DESC
            LIMIT ?
        """, (limit,))


# ── 模块级便捷函数 ───────────────────────────────

# 全局单例
_db_instance = None


def get_db(db_path: str = DB_PATH) -> Database:
    """获取数据库单例"""
    global _db_instance
    if _db_instance is None:
        _db_instance = Database(db_path)
    return _db_instance


def init_database(db_path: str = DB_PATH):
    """初始化数据库（程序启动时调用一次）"""
    db = Database(db_path)
    db.init_db()
    print("[DB] Database initialized successfully")
