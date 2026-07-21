"""
ThemeFonts — 全局字体定义
创建日期：2026-07-17
"""


class ThemeFonts:
    """全局字体定义"""

    FAMILY_QSS = (
        '"Microsoft YaHei", '
        '"Microsoft YaHei UI", '
        '"Segoe UI", '
        '"PingFang SC", '
        '"Noto Sans CJK SC", '
        'Arial, '
        'sans-serif'
    )

    FAMILY = "Microsoft YaHei"
    FAMILY_FALLBACKS = [
        "Microsoft YaHei", "Microsoft YaHei UI",
        "Segoe UI", "PingFang SC", "Noto Sans CJK SC", "Arial",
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
