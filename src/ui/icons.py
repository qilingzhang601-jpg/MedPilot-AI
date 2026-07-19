"""
文件名：icons.py
功能说明：AppIcons — 统一图标系统（当前使用 Emoji 占位，后续可替换为 SVG/IconFont）
创建日期：2026-07-19
"""


class AppIcons:
    """
    统一图标管理。

    当前使用 Emoji 字符串占位，方便后续统一替换为 SVG 或 IconFont 图标。

    用法：
        from src.ui.icons import AppIcons

        btn = QPushButton(f"{AppIcons.HOME} 首页")
        label = QLabel(AppIcons.STAR)
    """

    # ── 导航图标 ──────────────────────────────────────
    HOME        = "🏠"    # 首页
    LEARNING    = "🏆"    # 闯关练习
    EXAM        = "📝"    # 模拟考试
    IMPORT      = "📂"    # 导入题库
    WRONG       = "📌"    # 错题本
    ANALYTICS   = "📊"    # 数据分析
    SETTINGS    = "⚙️"    # 设置

    # ── 操作图标 ──────────────────────────────────────
    SEARCH      = "🔍"    # 搜索
    BACK        = "←"     # 返回
    NEXT        = "→"     # 前进
    CLOSE       = "✕"     # 关闭
    ADD         = "+"     # 新增
    EDIT        = "✏️"    # 编辑
    DELETE      = "🗑"    # 删除
    SAVE        = "💾"    # 保存
    REFRESH     = "🔄"    # 刷新
    UPLOAD      = "📤"    # 上传
    DOWNLOAD    = "📥"    # 下载
    FILTER      = "🔽"    # 筛选
    MENU        = "☰"     # 菜单
    MORE        = "…"     # 更多

    # ── 状态图标 ──────────────────────────────────────
    SUCCESS     = "✅"    # 成功 / 正确
    ERROR       = "❌"    # 失败 / 错误
    WARNING     = "⚠️"    # 警告
    INFO        = "ℹ️"    # 信息
    LOCK        = "🔒"    # 锁定
    UNLOCK      = "🔓"    # 解锁
    CHECK       = "✓"     # 勾选
    CROSS       = "✗"     # 叉号

    # ── 功能图标 ──────────────────────────────────────
    STAR        = "☆"     # 收藏（未收藏）
    STAR_FILLED = "★"     # 收藏（已收藏）
    BOOKMARK    = "🔖"    # 书签
    BOOK        = "📚"    # 题库 / 科目
    CLOCK       = "⏱"     # 时间
    CALENDAR    = "📅"    # 日期
    TARGET      = "🎯"    # 目标
    FIRE        = "🔥"    # 连续学习
    BULB        = "💡"    # 提示
    PIN         = "📌"    # 固定
    TAG         = "🏷"     # 标签
    LINK        = "🔗"    # 链接
    CHART       = "📈"    # 趋势图
    BAR_CHART   = "📊"    # 柱状图
    PIE_CHART   = "🥧"    # 饼图

    # ── AI 图标 ──────────────────────────────────────
    AI          = "🤖"    # AI 功能
    AI_STAR     = "✨"    # AI 亮点
    AI_BRAIN    = "🧠"    # AI 分析
    AI_CHAT     = "💬"    # AI 对话
    AI_MAGIC    = "🪄"    # AI 魔法

    # ── 用户图标 ──────────────────────────────────────
    USER        = "👤"    # 用户
    USERS       = "👥"    # 用户组
    PERSON      = "🧑"    # 个人

    # ── 科目图标 ──────────────────────────────────────
    MEDICAL     = "🩺"    # 西医综合
    ENGLISH     = "🔤"    # 考研英语
    POLITICS    = "📜"    # 考研政治

    # ── 统计图标 ──────────────────────────────────────
    SCORE       = "🏅"    # 得分
    STREAK      = "🔥"    # 连续天数
    TIME        = "⏳"    # 倒计时
    QUESTION    = "❓"    # 题目
    ANSWER      = "💬"    # 答案
    EXPLAIN     = "📖"    # 解析
    PROGRESS    = "📋"    # 进度

    # ── 天气/时间问候 ─────────────────────────────────
    SUN         = "☀️"    # 晴天 / 早上好
    MOON        = "🌙"    # 夜晚 / 晚安
    TEA         = "🍵"    # 午休
    MUSCLE      = "💪"    # 加油

    # ── 占位图标 ──────────────────────────────────────
    PLACEHOLDER = "📦"    # 通用占位

    # ── 播放控制 ──────────────────────────────────────
    PLAY        = "▶"     # 开始 / 播放
    PAUSE       = "⏸"     # 暂停
    STOP        = "⏹"     # 停止
    SKIP        = "⏭"     # 跳过
    PREVIOUS    = "⏮"     # 上一曲
