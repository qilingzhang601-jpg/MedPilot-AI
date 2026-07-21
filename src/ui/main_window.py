"""
文件名：main_window.py
功能说明：主窗口 — 侧边栏导航 V2（7 项统一图标）+ 页面切换
创建日期：2026-06-10
最后更新：2026-07-19 — Navigation V1：7 项导航 + 统一图标 + 统一效果
"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout,
    QLabel, QPushButton, QStackedWidget, QFrame,
)
from PyQt6.QtCore import Qt, QSize

from src.ui.widgets.gradient_bg import GradientBackground
from src.ui.home_page import HomePage
from src.ui.chapter import ChapterPage
from src.ui.ai_page import AIPage
from src.ui.exam_page import ExamPage
from src.ui.wrong_page import WrongPage
from src.ui.analytics_page import AnalyticsPage
from src.ui.theme import ThemeColors, ThemeDimens, ThemeFonts, build_global_qss
from src.ui.icons import AppIcons


class MainWindow(QMainWindow):
    def __init__(self, db=None):
        super().__init__()
        self._db = db
        self.setWindowTitle("MedPilot AI")
        self.setMinimumSize(QSize(900, 620))
        self.resize(1200, 760)
        self._nav_buttons = []
        self._build_ui()
        self._switch_page(0)

    # ═══════════════════════════════════════════════════
    # 整体布局
    # ═══════════════════════════════════════════════════

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        root = QHBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        root.addWidget(self._build_sidebar())
        root.addWidget(self._build_main_area(), 1)

        self.setStyleSheet(build_global_qss())

    # ═══════════════════════════════════════════════════
    # 侧边栏 (Navigation V1)
    # ═══════════════════════════════════════════════════

    def _build_sidebar(self) -> QWidget:
        sidebar = QWidget()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(ThemeDimens.SIDEBAR_WIDTH)

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # ── 品牌区域 ──────────────────────────────────
        layout.addWidget(self._build_brand())

        # ── 分隔线 ──────────────────────────────────
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setObjectName("sidebarDivider")
        layout.addWidget(line)

        # ── 导航区域 ──────────────────────────────────
        nav_container = QWidget()
        nav_container.setObjectName("sidebarNav")
        nav_layout = QVBoxLayout(nav_container)
        nav_layout.setContentsMargins(8, 8, 8, 8)
        nav_layout.setSpacing(2)

        nav_items = [
            (AppIcons.HOME,      "Dashboard"),
            (AppIcons.LEARNING,  "学习中心"),
            (AppIcons.AI,        "AI 学习中心"),
            (AppIcons.EXAM,      "模拟考试"),
            (AppIcons.WRONG,     "错题本"),
            (AppIcons.ANALYTICS, "数据中心"),
            (AppIcons.SETTINGS,  "设置"),
        ]
        for i, (icon, name) in enumerate(nav_items):
            btn = self._build_nav_button(icon, name)
            btn.clicked.connect(lambda checked, idx=i: self._switch_page(idx))
            self._nav_buttons.append(btn)
            nav_layout.addWidget(btn)

        nav_layout.addStretch()
        layout.addWidget(nav_container, 1)

        # ── 用户区域 ──────────────────────────────────
        layout.addWidget(self._build_user_info())

        return sidebar

    # ── 品牌区域 ─────────────────────────────────────

    def _build_brand(self) -> QWidget:
        container = QWidget()
        container.setObjectName("sidebarBrand")

        vbox = QVBoxLayout(container)
        vbox.setContentsMargins(20, 20, 20, 16)
        vbox.setSpacing(0)

        logo_row = QHBoxLayout()
        logo_row.setSpacing(12)

        logo = QLabel("M")
        logo.setFixedSize(36, 36)
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo.setStyleSheet(
            f"background-color: {ThemeColors.PRIMARY};"
            f"color: {ThemeColors.TEXT_ON_DARK};"
            f"font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold;"
            f"border-radius: 18px;"
        )
        logo_row.addWidget(logo)

        title_col = QVBoxLayout()
        title_col.setSpacing(1)

        brand_title = QLabel("MedPilot")
        brand_title.setStyleSheet(
            f"color: {ThemeColors.TEXT_ON_DARK};"
            f"font-size: {ThemeFonts.SIZE_MD}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        title_col.addWidget(brand_title)

        brand_sub = QLabel("AI Medical Study")
        brand_sub.setStyleSheet(
            f"color: rgba(255,255,255,0.45);"
            f"font-size: {ThemeFonts.SIZE_XS}px;"
            f"background: transparent;"
        )
        title_col.addWidget(brand_sub)

        logo_row.addLayout(title_col)
        logo_row.addStretch()
        vbox.addLayout(logo_row)

        return container

    # ── 导航按钮 (统一 ObjectName + 全局 QSS) ────────

    def _build_nav_button(self, icon_text: str, label_text: str) -> QPushButton:
        btn = QPushButton()
        btn.setObjectName("navItem")
        btn.setCheckable(True)
        btn.setFixedHeight(ThemeDimens.NAV_ITEM_HEIGHT)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        # 不写内联样式，全部由 build_global_qss() 中 #navItem 控制

        inner = QHBoxLayout(btn)
        inner.setContentsMargins(14, 0, 14, 0)
        inner.setSpacing(12)

        icon_lbl = QLabel(icon_text)
        icon_lbl.setFixedWidth(22)
        icon_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon_lbl.setStyleSheet("font-size: 15px; background: transparent;")

        text_lbl = QLabel(label_text)
        text_lbl.setStyleSheet("background: transparent;")

        inner.addWidget(icon_lbl)
        inner.addWidget(text_lbl)
        inner.addStretch()
        return btn

    # ── 用户信息 ─────────────────────────────────────

    def _build_user_info(self) -> QWidget:
        container = QWidget()
        container.setObjectName("sidebarUser")

        top_line = QFrame()
        top_line.setFrameShape(QFrame.Shape.HLine)
        top_line.setStyleSheet(
            f"color: rgba(255,255,255,0.08);"
            f"background-color: rgba(255,255,255,0.08);"
            f"max-height: 1px;"
        )

        vbox = QVBoxLayout(container)
        vbox.setContentsMargins(16, 12, 16, 16)
        vbox.setSpacing(0)
        vbox.addWidget(top_line)
        vbox.addSpacing(12)

        user_row = QHBoxLayout()
        user_row.setSpacing(10)

        avatar = QLabel(AppIcons.USER)
        avatar.setFixedSize(36, 36)
        avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        avatar.setStyleSheet(
            f"background-color: rgba(255,255,255,0.10);"
            f"font-size: 16px;"
            f"border-radius: 18px;"
        )
        user_row.addWidget(avatar)

        info_col = QVBoxLayout()
        info_col.setSpacing(1)

        username = QLabel("医学生")
        username.setStyleSheet(
            f"color: {ThemeColors.TEXT_ON_DARK};"
            f"font-size: {ThemeFonts.SIZE_SM}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        info_col.addWidget(username)

        level = QLabel("Lv.1 初学者")
        level.setStyleSheet(
            f"color: rgba(255,255,255,0.40);"
            f"font-size: {ThemeFonts.SIZE_XS}px;"
            f"background: transparent;"
        )
        info_col.addWidget(level)

        user_row.addLayout(info_col)
        user_row.addStretch()
        vbox.addLayout(user_row)

        return container

    # ═══════════════════════════════════════════════════
    # 主区域 — Topbar + Page Stack
    # ═══════════════════════════════════════════════════

    def _build_main_area(self):
        main_area = GradientBackground()
        main_area.setObjectName("mainArea")

        layout = QVBoxLayout(main_area)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self._topbar_title = QLabel("Dashboard")
        topbar = self._build_topbar()
        layout.addWidget(topbar)

        self._stack = QStackedWidget()
        self._stack.setObjectName("pageStack")

        # 0-6: 导航页面
        self._stack.addWidget(HomePage(db=self._db))       # 0 Dashboard
        self._stack.addWidget(ChapterPage(db=self._db))     # 1 学习中心
        self._stack.addWidget(AIPage())                     # 2 AI 学习中心
        self._stack.addWidget(ExamPage())                   # 3 模拟考试
        self._stack.addWidget(WrongPage(db=self._db))       # 4 错题本
        self._stack.addWidget(AnalyticsPage(db=self._db))   # 5 数据中心
        self._stack.addWidget(self._build_placeholder(      # 6 设置
            AppIcons.SETTINGS, "设置",
            "偏好设置 · 主题切换 · 账号管理\n即将上线"
        ))

        layout.addWidget(self._stack, 1)
        return main_area

    def _build_topbar(self):
        topbar = QWidget()
        topbar.setObjectName("topbar")
        topbar.setFixedHeight(ThemeDimens.TOPBAR_HEIGHT)

        layout = QHBoxLayout(topbar)
        layout.setContentsMargins(24, 0, 24, 0)

        self._topbar_title.setObjectName("pageTitle")
        layout.addWidget(self._topbar_title)
        layout.addStretch()

        user = QLabel("备战 2026")
        user.setObjectName("userLabel")
        layout.addWidget(user)

        return topbar

    def _build_placeholder(self, icon: str, title: str, desc: str) -> QWidget:
        """构建占位页面"""
        page = QWidget()
        page.setStyleSheet("background: transparent;")

        vbox = QVBoxLayout(page)
        vbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vbox.setSpacing(ThemeDimens.ITEM_SPACING)

        icon_label = QLabel(icon)
        icon_label.setStyleSheet(
            f"font-size: 48px; background: transparent;"
        )
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vbox.addWidget(icon_label)

        title_label = QLabel(title)
        title_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_PRIMARY};"
            f"font-size: {ThemeFonts.SIZE_XL}px;"
            f"font-weight: bold;"
            f"background: transparent;"
        )
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vbox.addWidget(title_label)

        desc_label = QLabel(desc)
        desc_label.setStyleSheet(
            f"color: {ThemeColors.TEXT_SECONDARY};"
            f"font-size: {ThemeFonts.SIZE_BODY}px;"
            f"background: transparent;"
        )
        desc_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vbox.addWidget(desc_label)

        return page

    # ═══════════════════════════════════════════════════
    # 页面切换
    # ═══════════════════════════════════════════════════

    PAGE_TITLES = [
        "Dashboard",
        "学习中心",
        "AI 学习中心",
        "模拟考试",
        "错题本",
        "数据中心",
        "设置",
    ]

    def _switch_page(self, index: int):
        for i, btn in enumerate(self._nav_buttons):
            btn.setChecked(i == index)

        self._stack.setCurrentIndex(index)
        self._topbar_title.setText(self.PAGE_TITLES[index])

        # 0: Dashboard → refresh
        if index == 0:
            home = self._stack.widget(0)
            if hasattr(home, "refresh_data"):
                home.refresh_data()

        # 1: 学习中心 → refresh
        if index == 1:
            chapter = self._stack.widget(1)
            if hasattr(chapter, "refresh_data"):
                chapter.refresh_data()

        # 4: 错题本 → refresh
        if index == 4:
            wrong = self._stack.widget(4)
            if hasattr(wrong, "refresh_data"):
                wrong.refresh_data()

        # 5: 数据中心 → refresh
        if index == 5:
            analytics = self._stack.widget(5)
            if hasattr(analytics, "refresh_data"):
                analytics.refresh_data()
