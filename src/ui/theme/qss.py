"""
build_global_qss — 全局 QSS 样式表生成
创建日期：2026-07-17
"""

from src.ui.theme.colors import ThemeColors
from src.ui.theme.dimens import ThemeDimens
from src.ui.theme.fonts import ThemeFonts


def build_global_qss() -> str:
    """构建全局样式表"""
    c = ThemeColors; d = ThemeDimens; f = ThemeFonts

    return f"""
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

        QWidget#gradientBg {{ background: transparent; }}
        QStackedWidget#pageStack {{ background: transparent; }}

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

        QLabel#sectionTitle {{
            color: {c.TEXT_PRIMARY};
            font-size: {f.SIZE_MD}px;
            font-weight: bold;
        }}

        QLabel#subjectIcon {{ font-size: 22px; }}
        QLabel#subjectName {{
            font-size: {f.SIZE_MD}px;
            font-weight: bold;
            color: {c.TEXT_PRIMARY};
        }}
        QLabel#subjectCount {{
            font-size: {f.SIZE_SM}px;
            color: {c.TEXT_SECONDARY};
        }}

        QLabel#recordLine {{
            color: {c.TEXT_SECONDARY};
            font-size: {f.SIZE_SM}px;
            padding: 2px 0;
        }}

        QLabel#greetingLabel {{
            color: {c.TEXT_PRIMARY};
            font-size: {f.SIZE_XXL}px;
            font-weight: bold;
        }}
        QLabel#dateLabel {{
            color: {c.TEXT_HINT};
            font-size: {f.SIZE_BODY}px;
        }}

        QLabel#placeholderIcon {{ font-size: 48px; }}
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

        QPushButton#successBtn {{
            background-color: {c.SUCCESS};
            color: {c.TEXT_ON_DARK};
            border: none;
            border-radius: 8px;
            padding: 8px 20px;
            font-size: {f.SIZE_BODY}px;
            font-weight: bold;
        }}
        QPushButton#successBtn:hover {{ background-color: #4DAE8E; }}
        QPushButton#successBtn:disabled {{
            background-color: #CBD5E1;
            color: #94A3B8;
        }}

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

        QPushButton#dangerBtn {{
            background-color: {c.ERROR};
            color: {c.TEXT_ON_DARK};
            border: none;
            border-radius: 8px;
            padding: 8px 20px;
            font-size: {f.SIZE_BODY}px;
            font-weight: bold;
        }}
        QPushButton#dangerBtn:hover {{ background-color: #C96A5D; }}
        QPushButton#dangerBtn:disabled {{
            background-color: #CBD5E1;
            color: #94A3B8;
        }}

        QPushButton#aiBtn {{
            background-color: {c.AI_INDIGO};
            color: {c.TEXT_ON_DARK};
            border: none;
            border-radius: 8px;
            padding: 8px 20px;
            font-size: {f.SIZE_BODY}px;
            font-weight: bold;
        }}
        QPushButton#aiBtn:hover {{ background-color: #5558E0; }}
        QPushButton#aiBtn:disabled {{
            background-color: #CBD5E1;
            color: #94A3B8;
        }}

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

        QPushButton#chapterStartBtn {{
            background-color: {c.PRIMARY};
            color: {c.TEXT_ON_DARK};
            border: none;
            border-radius: 8px;
            padding: 8px 0px;
            font-size: {f.SIZE_BODY}px;
            font-weight: bold;
        }}
        QPushButton#chapterStartBtn:hover {{ background-color: {c.PRIMARY_HOVER}; }}

        QComboBox {{
            border: 1px solid rgba(0,0,0,0.08);
            border-radius: 8px;
            padding: 8px 12px;
            font-size: {f.SIZE_BODY}px;
            background-color: {c.SURFACE_WHITE};
            color: {c.TEXT_PRIMARY};
        }}
        QComboBox:hover {{ border-color: rgba(0,0,0,0.15); }}
        QComboBox:focus {{ border-color: {c.PRIMARY}; }}
        QComboBox::drop-down {{ border: none; width: 24px; }}

        QTableWidget {{
            background-color: {c.CARD_BG};
            border: 1px solid {c.CARD_BORDER_TOP};
            border-bottom: 1px solid {c.CARD_BORDER_BOTTOM};
            border-radius: {d.CARD_RADIUS}px;
            gridline-color: rgba(0,0,0,0.04);
            font-size: {f.SIZE_BODY}px;
        }}
        QTableWidget::item {{ padding: 8px 12px; }}
        QHeaderView::section {{
            background-color: {c.PRIMARY_BG};
            color: {c.TEXT_PRIMARY};
            font-weight: bold;
            font-size: {f.SIZE_SM}px;
            padding: 10px 12px;
            border: none;
            border-bottom: 2px solid rgba(0,0,0,0.06);
        }}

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
