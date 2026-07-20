"""
文件名：main.py
功能说明：程序入口 — Phase 1 主界面版本
创建日期：2026-06-10
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from PyQt6.QtWidgets import QApplication
except ImportError:
    print("错误：未找到 PyQt6，请运行：pip install PyQt6")
    sys.exit(1)

from src.ui.main_window import MainWindow


def main():
    # 初始化数据库（建表 + 预填数据）
    from src.core.database import init_database
    init_database()

    app = QApplication(sys.argv)
    app.setApplicationName("MedPilot AI")

    # 全局字体兜底 — 确保中文正常渲染
    from PyQt6.QtGui import QFont
    from src.ui.theme import ThemeFonts
    font = QFont(ThemeFonts.FAMILY, ThemeFonts.SIZE_BODY)
    font.setFamilies(ThemeFonts.FAMILY_FALLBACKS)
    app.setFont(font)

    from src.core.database import get_db
    window = MainWindow(db=get_db())
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
