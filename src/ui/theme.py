"""
文件名：theme.py
功能说明：集中化主题模块 — 色彩、尺寸、字体、阴影工厂、全局 QSS 生成
创建日期：2026-07-17
"""

from PyQt6.QtWidgets import QGraphicsDropShadowEffect
from PyQt6.QtGui import QColor


# ═══════════════════════════════════════════════
# 色彩常量
# ═══════════════════════════════════════════════

class ThemeColors:
    """全局色彩定义"""

    # ── 背景渐变 ──
    BG_GRADIENT_TOP = "#E6ECF5"
    BG_GRADIENT_BOTTOM = "#F2EEF8"

    # ── 侧边栏 ──
    SIDE_BG = "#253757"
    SIDE_HOVER = "rgba(255,255,255,0.07)"
    SIDE_ACTIVE_BG = "rgba(255,255,255,0.11)"
    SIDE_ACTIVE_BORDER = "#6FA8DC"

    # ── 主色调 ──
    PRIMARY = "#4A8ED6"
    PRIMARY_HOVER = "#3D7DC4"
    PRIMARY_LIGHT = "#7BB2E8"
    PRIMARY_BG = "#EBF3FB"

    # ═══════════════════════════════════════════════
    # Medical Glass V2 Design Tokens
    # ═══════════════════════════════════════════════

    # ── Neutral Gray Scale ──
    GRAY_50 = "#F8FAFC"
    GRAY_100 = "#F1F5F9"
    GRAY_200 = "#E2E8F0"
    GRAY_300 = "#CBD5E1"
    GRAY_400 = "#94A3B8"
    GRAY_500 = "#64748B"
    GRAY_600 = "#475569"
    GRAY_700 = "#334155"
    GRAY_800 = "#1E293B"
    GRAY_900 = "#0F172A"

    # ── AI Brand Colors ──
    AI_BLUE = "#3B82F6"
    AI_INDIGO = "#6366F1"
    AI_PURPLE = "#8B5CF6"

    # ── Surface Colors ──
    SURFACE = "#FFFFFF"
    SURFACE_SECONDARY = "#F8FAFC"

    # ── Glass Colors ──
    GLASS_LIGHT = "rgba(255,255,255,0.78)"
    GLASS_MEDIUM = "rgba(255,255,255,0.65)"
    GLASS_BORDER = "rgba(255,255,255,0.45)"
    GLASS_HIGHLIGHT = "rgba(255,255,255,0.90)"

    # ── Divider ──
    DIVIDER_LIGHT = "rgba(15,23,42,0.06)"

    # ── 功能色 ──
    SUCCESS = "#5EBE9E"
    SUCCESS_LIGHT = "#D2F0E6"
    SUCCESS_BG = "#EEF9F5"
    WARNING = "#E3C065"
    WARNING_LIGHT = "#FBF3DB"
    ERROR = "#E07869"
    ERROR_LIGHT = "#FDE8E4"

    # ── 文字 ──
    TEXT_PRIMARY = "#253757"
    TEXT_SECONDARY = "#6B7D95"
    TEXT_HINT = "#9AACBF"
    TEXT_ON_DARK = "#FFFFFF"

    # ── 卡片 ──
    CARD_BG = "rgba(255,255,255,0.60)"
    CARD_BG_HOVER = "rgba(255,255,255,0.75)"
    CARD_BORDER_TOP = "rgba(255,255,255,0.85)"
    CARD_BORDER_BOTTOM = "rgba(0,0,0,0.05)"

    # ── 表面 ──
    SURFACE_WHITE = "#FFFFFF"
    TOPBAR_BG = "rgba(255,255,255,0.72)"

    # ── 科目强调色 ──
    SUBJECT_MEDICAL = "#6FA8DC"
    SUBJECT_ENGLISH = "#5EBE9E"
    SUBJECT_POLITICS = "#E3C065"

    # ── 分割线 ──
    DIVIDER = "rgba(0,0,0,0.06)"


# ═══════════════════════════════════════════════
# 尺寸常量
# ═══════════════════════════════════════════════

class ThemeDimens:
    """全局尺寸与间距定义"""

    SIDEBAR_WIDTH = 220
    TOPBAR_HEIGHT = 56
    CARD_RADIUS = 14
    CARD_PADDING = 20
    PAGE_MARGIN = 24
    SECTION_SPACING = 20
    ITEM_SPACING = 12
    STAT_CARD_MIN_HEIGHT = 130
    NAV_ITEM_HEIGHT = 48
    ICON_CIRCLE_SIZE = 48
    DONUT_SIZE_SM = 64
    DONUT_SIZE_MD = 76
    DONUT_SIZE_LG = 90
    MINI_PROGRESS_HEIGHT = 4


# ═══════════════════════════════════════════════
# 字体常量
# ═══════════════════════════════════════════════

class ThemeFonts:
    """全局字体定义"""

    # QSS font-family 字符串 — 用于 build_global_qss()
    FAMILY_QSS = (
        '"Microsoft YaHei", '
        '"Microsoft YaHei UI", '
        '"Segoe UI", '
        '"PingFang SC", '
        '"Noto Sans CJK SC", '
        'Arial, '
        'sans-serif'
    )

    # 程序化获取 QFont 时的首选字体名
    FAMILY = "Microsoft YaHei"

    # Fallback 列表（用于 QApplication.setFont 或 FontDialog）
    FAMILY_FALLBACKS = [
        "Microsoft YaHei",
        "Microsoft YaHei UI",
        "Segoe UI",
        "PingFang SC",
        "Noto Sans CJK SC",
        "Arial",
    ]

    SIZE_XS = 10
    SIZE_SM = 12
    SIZE_BODY = 13
    SIZE_MD = 14
    SIZE_LG = 16
    SIZE_XL = 18
    SIZE_XXL = 24
    SIZE_HERO = 32
    SIZE_STAT = 28


# ═══════════════════════════════════════════════
# 阴影工厂
# ═══════════════════════════════════════════════

def create_shadow(blur_radius=20, offset_y=4, opacity=30):
    """
    创建 QGraphicsDropShadowEffect。

    参数：
        blur_radius: 模糊半径（默认 20）
        offset_y: 垂直偏移（默认 4）
        opacity: 阴影不透明度 0~255（默认 30）
    返回：
        QGraphicsDropShadowEffect
    """
    shadow = QGraphicsDropShadowEffect()
    shadow.setBlurRadius(blur_radius)
    shadow.setOffset(0, offset_y)
    shadow.setColor(QColor(0, 0, 0, opacity))
    return shadow


# ═══════════════════════════════════════════════
# 全局 QSS 生成
# ═══════════════════════════════════════════════

def build_global_qss() -> str:
    """
    构建全局样式表。

    返回：
        str: 完整的 QSS 字符串
    """
    c = ThemeColors
    d = ThemeDimens
    f = ThemeFonts

    return f"""
        /* ═══════════════════════════════════════
           全局基础 — 统一字体 + 颜色
           ═══════════════════════════════════════ */
        QMainWindow, QWidget, QLabel, QPushButton,
        QLineEdit, QTextEdit, QPlainTextEdit,
        QComboBox, QListWidget, QTableWidget,
        QTreeWidget, QTextBrowser, QGroupBox,
        QCheckBox, QRadioButton, QSpinBox,
        QDoubleSpinBox, QDateEdit, QTimeEdit {{
            font-family: {f.FAMILY_QSS};
            font-size: {f.SIZE_BODY}px;
            color: {c.TEXT_PRIMARY};
        }}

        /* ═══════════════════════════════════════
           侧边栏
           ═══════════════════════════════════════ */
        QWidget#sidebar {{
            background-color: {c.SIDE_BG};
        }}
        QWidget#sidebarHeader {{
            background-color: {c.SIDE_BG};
        }}
        QFrame#sidebarDivider {{
            color: rgba(255,255,255,0.08);
            background-color: rgba(255,255,255,0.08);
            max-height: 1px;
        }}
        QLabel#sidebarTitle {{
            color: {c.TEXT_ON_DARK};
            font-size: {f.SIZE_MD}px;
            font-weight: bold;
        }}
        QLabel#sidebarSubtitle {{
            color: rgba(255,255,255,0.45);
            font-size: {f.SIZE_XS + 1}px;
        }}
        QLabel#versionLabel {{
            color: rgba(255,255,255,0.25);
            font-size: {f.SIZE_XS}px;
        }}

        /* ── 导航按钮 ── */
        QPushButton#navItem {{
            background-color: transparent;
            color: rgba(255,255,255,0.55);
            border: none;
            border-left: 3px solid transparent;
            border-radius: 10px;
            text-align: left;
            padding: 0px;
            font-size: {f.SIZE_BODY}px;
            font-weight: normal;
        }}
        QPushButton#navItem:hover {{
            background-color: {c.SIDE_HOVER};
            color: rgba(255,255,255,0.85);
            border-radius: 10px;
        }}
        QPushButton#navItem:checked {{
            background-color: {c.SIDE_ACTIVE_BG};
            border-left: 3px solid {c.SIDE_ACTIVE_BORDER};
            border-radius: 10px;
            color: {c.TEXT_ON_DARK};
            font-weight: bold;
        }}
        QPushButton#navItem QLabel {{
            background: transparent;
            color: inherit;
            font-size: {f.SIZE_BODY}px;
        }}

        /* ═══════════════════════════════════════
           顶栏
           ═══════════════════════════════════════ */
        QWidget#topbar {{
            background-color: {c.TOPBAR_BG};
            border-bottom: 1px solid {c.DIVIDER};
        }}
        QLabel#pageTitle {{
            color: {c.TEXT_PRIMARY};
            font-size: {f.SIZE_XL}px;
            font-weight: bold;
        }}
        QLabel#userLabel {{
            color: {c.TEXT_SECONDARY};
            font-size: {f.SIZE_BODY}px;
        }}

        /* ═══════════════════════════════════════
           渐变背景
           ═══════════════════════════════════════ */
        QWidget#gradientBg {{
            background: transparent;
        }}
        QStackedWidget#pageStack {{
            background: transparent;
        }}

        /* ═══════════════════════════════════════
           毛玻璃卡片
           ═══════════════════════════════════════ */
        QFrame#glassCard {{
            background-color: {c.CARD_BG};
            border: 1px solid {c.CARD_BORDER_TOP};
            border-bottom: 1px solid {c.CARD_BORDER_BOTTOM};
            border-right: 1px solid {c.CARD_BORDER_BOTTOM};
            border-radius: {d.CARD_RADIUS}px;
        }}
        QFrame#glassCard:hover {{
            background-color: {c.CARD_BG_HOVER};
        }}

        /* ═══════════════════════════════════════
           统计卡片（首页）
           ═══════════════════════════════════════ */
        QLabel#statLabel {{
            color: {c.TEXT_SECONDARY};
            font-size: {f.SIZE_SM - 1}px;
        }}
        QLabel#statValue {{
            color: {c.TEXT_PRIMARY};
            font-size: {f.SIZE_STAT}px;
            font-weight: bold;
        }}
        QLabel#statSub {{
            color: {c.TEXT_HINT};
            font-size: {f.SIZE_SM}px;
        }}

        /* ═══════════════════════════════════════
           节标题
           ═══════════════════════════════════════ */
        QLabel#sectionTitle {{
            color: {c.TEXT_PRIMARY};
            font-size: {f.SIZE_MD}px;
            font-weight: bold;
        }}

        /* ═══════════════════════════════════════
           科目卡片（首页）
           ═══════════════════════════════════════ */
        QLabel#subjectIcon {{
            font-size: 22px;
        }}
        QLabel#subjectName {{
            font-size: {f.SIZE_MD}px;
            font-weight: bold;
            color: {c.TEXT_PRIMARY};
        }}
        QLabel#subjectCount {{
            font-size: {f.SIZE_SM}px;
            color: {c.TEXT_SECONDARY};
        }}

        /* ═══════════════════════════════════════
           最近记录
           ═══════════════════════════════════════ */
        QLabel#recordLine {{
            color: {c.TEXT_SECONDARY};
            font-size: {f.SIZE_SM}px;
            padding: 2px 0;
        }}

        /* ═══════════════════════════════════════
           问候语
           ═══════════════════════════════════════ */
        QLabel#greetingLabel {{
            color: {c.TEXT_PRIMARY};
            font-size: {f.SIZE_XXL}px;
            font-weight: bold;
        }}
        QLabel#dateLabel {{
            color: {c.TEXT_HINT};
            font-size: {f.SIZE_BODY}px;
        }}

        /* ═══════════════════════════════════════
           占位符页面
           ═══════════════════════════════════════ */
        QLabel#placeholderIcon {{
            font-size: 48px;
        }}
        QLabel#placeholderTitle {{
            font-size: {f.SIZE_XL}px;
            font-weight: bold;
            color: {c.TEXT_PRIMARY};
            margin-top: 8px;
        }}
        QLabel#placeholderDesc {{
            font-size: {f.SIZE_BODY}px;
            color: {c.TEXT_SECONDARY};
            margin-top: 6px;
        }}
        QLabel#placeholderText {{
            color: {c.TEXT_HINT};
            font-size: {f.SIZE_BODY}px;
            padding: 20px;
        }}

        /* ═══════════════════════════════════════
           主按钮
           ═══════════════════════════════════════ */
        QPushButton#primaryBtn {{
            background-color: {c.PRIMARY};
            color: {c.TEXT_ON_DARK};
            border: none;
            border-radius: 8px;
            padding: 8px 20px;
            font-size: {f.SIZE_BODY}px;
            font-weight: bold;
        }}
        QPushButton#primaryBtn:hover {{
            background-color: {c.PRIMARY_HOVER};
        }}

        /* ═══════════════════════════════════════
           次要按钮
           ═══════════════════════════════════════ */
        QPushButton#secondaryBtn {{
            background-color: {c.SURFACE_WHITE};
            color: {c.TEXT_SECONDARY};
            border: 1px solid rgba(0,0,0,0.08);
            border-radius: 8px;
            padding: 8px 18px;
            font-size: {f.SIZE_BODY}px;
        }}
        QPushButton#secondaryBtn:hover {{
            background-color: #F1F5F9;
            border-color: rgba(0,0,0,0.12);
        }}

        /* ═══════════════════════════════════════
           成功按钮
           ═══════════════════════════════════════ */
        QPushButton#successBtn {{
            background-color: {c.SUCCESS};
            color: {c.TEXT_ON_DARK};
            border: none;
            border-radius: 8px;
            padding: 8px 20px;
            font-size: {f.SIZE_BODY}px;
            font-weight: bold;
        }}
        QPushButton#successBtn:hover {{
            background-color: #4DAE8E;
        }}
        QPushButton#successBtn:disabled {{
            background-color: #CBD5E1;
            color: #94A3B8;
        }}

        /* ═══════════════════════════════════════
           幽灵按钮
           ═══════════════════════════════════════ */
        QPushButton#ghostBtn {{
            background-color: transparent;
            color: {c.TEXT_SECONDARY};
            border: 1px solid transparent;
            border-radius: 8px;
            padding: 8px 18px;
            font-size: {f.SIZE_BODY}px;
        }}
        QPushButton#ghostBtn:hover {{
            background-color: rgba(0,0,0,0.04);
            border-color: rgba(0,0,0,0.06);
        }}

        /* ═══════════════════════════════════════
           危险按钮
           ═══════════════════════════════════════ */
        QPushButton#dangerBtn {{
            background-color: {c.ERROR};
            color: {c.TEXT_ON_DARK};
            border: none;
            border-radius: 8px;
            padding: 8px 20px;
            font-size: {f.SIZE_BODY}px;
            font-weight: bold;
        }}
        QPushButton#dangerBtn:hover {{
            background-color: #C96A5D;
        }}
        QPushButton#dangerBtn:disabled {{
            background-color: #CBD5E1;
            color: #94A3B8;
        }}

        /* ═══════════════════════════════════════
           AI 按钮
           ═══════════════════════════════════════ */
        QPushButton#aiBtn {{
            background-color: {c.AI_INDIGO};
            color: {c.TEXT_ON_DARK};
            border: none;
            border-radius: 8px;
            padding: 8px 20px;
            font-size: {f.SIZE_BODY}px;
            font-weight: bold;
        }}
        QPushButton#aiBtn:hover {{
            background-color: #5558E0;
        }}
        QPushButton#aiBtn:disabled {{
            background-color: #CBD5E1;
            color: #94A3B8;
        }}

        /* ═══════════════════════════════════════
           科目胶囊按钮
           ═══════════════════════════════════════ */
        QPushButton#subjectPill {{
            background: transparent;
            color: {c.TEXT_SECONDARY};
            border: 1px solid rgba(0,0,0,0.06);
            border-radius: 20px;
            padding: 8px 20px;
            font-size: {f.SIZE_BODY}px;
        }}
        QPushButton#subjectPill:hover {{
            background: {c.CARD_BG};
            border-color: rgba(0,0,0,0.10);
        }}
        QPushButton#subjectPill:checked {{
            background: {c.PRIMARY};
            color: {c.TEXT_ON_DARK};
            border: 1px solid {c.PRIMARY};
            font-weight: bold;
        }}

        /* ═══════════════════════════════════════
           章节开始练习按钮
           ═══════════════════════════════════════ */
        QPushButton#chapterStartBtn {{
            background-color: {c.PRIMARY};
            color: {c.TEXT_ON_DARK};
            border: none;
            border-radius: 8px;
            padding: 8px 0px;
            font-size: {f.SIZE_BODY}px;
            font-weight: bold;
        }}
        QPushButton#chapterStartBtn:hover {{
            background-color: {c.PRIMARY_HOVER};
        }}

        /* ═══════════════════════════════════════
           ComboBox
           ═══════════════════════════════════════ */
        QComboBox {{
            border: 1px solid rgba(0,0,0,0.08);
            border-radius: 8px;
            padding: 8px 12px;
            font-size: {f.SIZE_BODY}px;
            background-color: {c.SURFACE_WHITE};
            color: {c.TEXT_PRIMARY};
        }}
        QComboBox:hover {{
            border-color: rgba(0,0,0,0.15);
        }}
        QComboBox:focus {{
            border-color: {c.PRIMARY};
        }}
        QComboBox::drop-down {{
            border: none;
            width: 24px;
        }}

        /* ═══════════════════════════════════════
           表格
           ═══════════════════════════════════════ */
        QTableWidget {{
            background-color: {c.CARD_BG};
            border: 1px solid {c.CARD_BORDER_TOP};
            border-bottom: 1px solid {c.CARD_BORDER_BOTTOM};
            border-radius: {d.CARD_RADIUS}px;
            gridline-color: rgba(0,0,0,0.04);
            font-size: {f.SIZE_BODY}px;
        }}
        QTableWidget::item {{
            padding: 8px 12px;
        }}
        QHeaderView::section {{
            background-color: {c.PRIMARY_BG};
            color: {c.TEXT_PRIMARY};
            font-weight: bold;
            font-size: {f.SIZE_SM}px;
            padding: 10px 12px;
            border: none;
            border-bottom: 2px solid rgba(0,0,0,0.06);
        }}

        /* ═══════════════════════════════════════
           进度条
           ═══════════════════════════════════════ */
        QProgressBar {{
            background-color: rgba(0,0,0,0.04);
            border: none;
            border-radius: 2px;
            height: 4px;
            text-align: center;
        }}
        QProgressBar::chunk {{
            background-color: {c.PRIMARY};
            border-radius: 2px;
        }}

        /* ═══════════════════════════════════════
           文件拖拽区
           ═══════════════════════════════════════ */
        QFrame#importDropZone {{
            background-color: {c.CARD_BG};
            border: 2px dashed rgba(0,0,0,0.08);
            border-radius: {d.CARD_RADIUS}px;
            min-height: 100px;
        }}
        QFrame#importDropZone:hover {{
            border-color: {c.PRIMARY};
            background-color: {c.CARD_BG_HOVER};
        }}

        /* ═══════════════════════════════════════
           章节卡片
           ═══════════════════════════════════════ */
        QLabel#chapterName {{
            font-size: {f.SIZE_MD + 1}px;
            font-weight: bold;
            color: {c.TEXT_PRIMARY};
        }}
        QLabel#chapterStats {{
            font-size: {f.SIZE_SM}px;
            color: {c.TEXT_SECONDARY};
        }}
        QLabel#chapterLocked {{
            font-size: {f.SIZE_SM}px;
            color: {c.TEXT_HINT};
        }}
    """


# ═══════════════════════════════════════════════
# 问候语工具
# ═══════════════════════════════════════════════

def get_greeting() -> str:
    """根据当前时间返回问候语"""
    import datetime
    hour = datetime.datetime.now().hour
    if hour < 6:
        return "夜深了，注意休息 🌙"
    elif hour < 12:
        return "早上好，开启高效的一天 ☀️"
    elif hour < 14:
        return "中午好，适当休息一下 🍵"
    elif hour < 18:
        return "下午好，保持专注 💪"
    elif hour < 22:
        return "晚上好，今天收获满满 🌙"
    else:
        return "夜深了，注意休息 🌙"
