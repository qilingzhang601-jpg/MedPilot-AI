"""
BaseService — 服务基类
创建日期：2026-07-21

职责：持有 db、统一返回格式、日志占位。
"""

from src.core.database import Database


class BaseService:
    """所有 Service 的基类。"""

    def __init__(self, db: Database = None):
        self._db = db

    @property
    def db(self) -> Database | None:
        return self._db

    # ── 统一返回 ────────────────────────────────────────

    @staticmethod
    def ok(data=None) -> dict:
        return {"ok": True, "data": data}

    @staticmethod
    def fail(error: str) -> dict:
        return {"ok": False, "error": error}

    # ── 日志占位 ────────────────────────────────────────

    @staticmethod
    def log(msg: str):
        """后续替换为 logger.info(msg)"""
        print(f"[SVC] {msg}")
