# MedPilot AI — Design System

**版本：** V2.0
**更新：** 2026-07-19

---

## 一、颜色

### 主色调

| Token | 色值 | 用途 |
|-------|------|------|
| `PRIMARY` | `#4A8ED6` | 主按钮、选中态 |
| `PRIMARY_HOVER` | `#3D7DC4` | 主按钮悬停 |
| `PRIMARY_LIGHT` | `#7BB2E8` | 图标点缀 |
| `PRIMARY_BG` | `#EBF3FB` | 浅底背景 |

### 功能色

| Token | 色值 | 语义 |
|-------|------|------|
| `SUCCESS` | `#5EBE9E` | 正确/完成 |
| `SUCCESS_LIGHT` | `#D2F0E6` | 正确背景 |
| `WARNING` | `#E3C065` | 警告/中等 |
| `ERROR` | `#E07869` | 错误/危险 |
| `ERROR_LIGHT` | `#FDE8E4` | 错误背景 |

### AI 品牌色

| Token | 色值 | 用途 |
|-------|------|------|
| `AI_BLUE` | `#3B82F6` | AI 主色 |
| `AI_INDIGO` | `#6366F1` | AI 强调 |
| `AI_PURPLE` | `#8B5CF6` | AI 高级 |

### 中性灰阶

| Token | 色值 |
|-------|------|
| `GRAY_50` | `#F8FAFC` |
| `GRAY_100` | `#F1F5F9` |
| `GRAY_200` | `#E2E8F0` |
| `GRAY_300` | `#CBD5E1` |
| `GRAY_400` | `#94A3B8` |
| `GRAY_500` | `#64748B` |
| `GRAY_600` | `#475569` |
| `GRAY_700` | `#334155` |
| `GRAY_800` | `#1E293B` |
| `GRAY_900` | `#0F172A` |

### 毛玻璃

| Token | 色值 |
|-------|------|
| `GLASS_LIGHT` | `rgba(255,255,255,0.78)` |
| `GLASS_MEDIUM` | `rgba(255,255,255,0.65)` |
| `GLASS_BORDER` | `rgba(255,255,255,0.45)` |

### 文字色

| Token | 色值 | 用途 |
|-------|------|------|
| `TEXT_PRIMARY` | `#253757` | 正文/标题 |
| `TEXT_SECONDARY` | `#6B7D95` | 辅助信息 |
| `TEXT_HINT` | `#9AACBF` | 占位/提示 |
| `TEXT_ON_DARK` | `#FFFFFF` | 深底白字 |

---

## 二、按钮

| 组件 | 文件 | 变体 |
|------|------|------|
| **AppButton** | `widgets/app_button.py` | `PRIMARY` / `SECONDARY` / `GHOST` / `DANGER` |

**规格：** 高度 40px · 圆角 12px · 左右内边距 24px

---

## 三、间距

| Token | 值 | 用途 |
|-------|-----|------|
| `PAGE_MARGIN` | 24px | 页面四周 |
| `CARD_PADDING` | 20px | 卡片内边距 |
| `SECTION_SPACING` | 20px | 区块间距 |
| `ITEM_SPACING` | 12px | 元素间距 |
| `CARD_RADIUS` | 14px | 卡片圆角 |

---

## 四、字体

| Token | 大小 | 用途 |
|-------|------|------|
| `SIZE_HERO` | 32px | 首页大标题 |
| `SIZE_STAT` | 28px | 统计数字 |
| `SIZE_XXL` | 24px | 页面标题 |
| `SIZE_XL` | 18px | 章节标题 |
| `SIZE_LG` | 16px | 卡片标题 |
| `SIZE_MD` | 14px | 小标题 |
| `SIZE_BODY` | 13px | 正文 |
| `SIZE_SM` | 12px | 辅助文字 |
| `SIZE_XS` | 10px | 标签/徽章 |

**字体族：** `Microsoft YaHei, PingFang SC, Helvetica Neue, sans-serif`

---

## 五、图标

| 系统 | 文件 | 类型 |
|------|------|------|
| **AppIcons** | `src/ui/icons.py` | Emoji 占位 → 未来 SVG |

**分类：** 导航 / 操作 / 状态 / AI / 科目 / 统计

---

## 六、动画

| 状态 | 计划 |
|------|------|
| 页面切换 | ⬜ 待实现 |
| 卡片入场 | ⬜ 待实现 |
| 按钮 Hover | ✅ QSS hover（即时） |
| 答题反馈 | ✅ 颜色切换（即时） |
| Loading | ✅ setLoading 文字切换 |
| 数值变化 | ⬜ 待实现（计数动画） |
