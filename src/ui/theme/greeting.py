"""
get_greeting — 问候语工具
创建日期：2026-07-17
"""

import datetime


def get_greeting() -> str:
    """根据当前时间返回问候语"""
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
