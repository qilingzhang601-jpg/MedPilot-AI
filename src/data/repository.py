"""
Repository — 数据访问基类
创建日期：2026-07-21
"""

from src.core.database import Database


class Repository:
    """
    所有 Repository 的基类。

    封装 Database 实例，统一错误处理入口。

    用法：
        class QuizRepository(Repository):
            def get_questions(self, chapter_id):
                return self._db.get_questions_by_chapter(chapter_id)
    """

    def __init__(self, db: Database):
        self._db = db

    @property
    def db(self) -> Database:
        return self._db
