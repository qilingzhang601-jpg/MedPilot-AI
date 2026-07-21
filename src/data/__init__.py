"""
src.data — Repository Layer
所有数据访问统一通过 Repository，页面不直接操作 SQLite。
"""

from .repository import Repository
from .quiz_repository import QuizRepository
from .home_repository import HomeRepository
from .analytics_repository import AnalyticsRepository
from .ai_repository import AIRepository
from .exam_repository import ExamRepository
